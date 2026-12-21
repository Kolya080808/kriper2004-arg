#!/usr/bin/env python3
"""Resource-limited job queue daemon.

Runs at most max_jobs concurrent shell jobs.  Each slot is pinned to one CPU
from config.queue_cpus and niced, so queued jobs can never consume the whole machine.
State is stored as JSON files under state/jobs; logs under logs/.
"""
import errno
import fcntl
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE, "config.json")
STATE_DIR = os.path.join(BASE, "state")
JOBS_DIR = os.path.join(STATE_DIR, "jobs")
PENDING_DIR = os.path.join(STATE_DIR, "pending")
LOGS_DIR = os.path.join(BASE, "logs")
LOCK_PATH = os.path.join(STATE_DIR, "daemon.lock")


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def log(level, msg, **kw):
    rec = {"ts": now_iso(), "level": level, "msg": msg}
    rec.update(kw)
    line = json.dumps(rec, ensure_ascii=False)
    print(line, flush=True)
    try:
        with open(os.path.join(LOGS_DIR, "daemon.jsonl"), "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


class Job:
    def __init__(self, spec, proc=None, slot=None, cpu=None, status="queued"):
        self.spec = spec
        self.proc = proc
        self.slot = slot
        self.cpu = cpu
        self.status = status
        self.started = None
        self.ended = None
        self.log_path = spec["log_path"]
        self.log_fh = None

    def update(self):
        self.spec.update({
            "status": self.status,
            "slot": self.slot,
            "cpu": self.cpu,
            "pid": self.proc.pid if self.proc else self.spec.get("pid"),
            "started_at": self.started,
            "ended_at": self.ended,
            "exit_code": self.proc.returncode if self.proc is not None and self.proc.poll() is not None else self.spec.get("exit_code"),
        })
        write_json(os.path.join(JOBS_DIR, self.spec["id"] + ".json"), self.spec)


def load_jobs():
    jobs = {}
    if not os.path.isdir(JOBS_DIR):
        return jobs
    for fn in os.listdir(JOBS_DIR):
        if not fn.endswith(".json"):
            continue
        spec = read_json(os.path.join(JOBS_DIR, fn))
        if not spec or "id" not in spec:
            continue
        st = spec.get("status")
        if st in ("running", "queued"):
            # On daemon restart, do not pretend interrupted jobs are still active.
            pid = spec.get("pid")
            alive = False
            if st == "running" and pid:
                try:
                    os.kill(int(pid), 0)
                    alive = True
                except OSError:
                    alive = False
            if not alive:
                if st == "running":
                    spec["status"] = "interrupted"
                    spec["ended_at"] = now_iso()
                    write_json(os.path.join(JOBS_DIR, fn), spec)
                else:
                    jobs[spec["id"]] = Job(spec, status="queued")
    return jobs


def start_job(job, slot, cpu, cfg):
    job.status = "running"
    job.slot = slot
    job.cpu = cpu
    job.started = now_iso()
    timeout = int(job.spec.get("timeout") or cfg.get("default_timeout", 1800))
    env = os.environ.copy()
    env.update({
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMEXPR_NUM_THREADS": "1",
        "ORT_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1",
        "TOKENIZERS_PARALLELISM": "false",
    })
    # Build a command that: sets nice, restricts to one assigned CPU, enforces timeout.
    nice = int(job.spec.get("nice", cfg.get("nice", 10)))
    command = job.spec["command"]
    timeout_bin = shutil.which("timeout")
    taskset_bin = shutil.which("taskset")
    nice_bin = shutil.which("nice")
    inner = ["/bin/bash", "-lc", command]
    if timeout_bin:
        inner = [timeout_bin, "--signal=TERM", "--kill-after=10s", str(timeout)] + inner
    if taskset_bin:
        inner = [taskset_bin, "-c", str(cpu)] + inner
    if nice_bin:
        inner = [nice_bin, "-n", str(nice)] + inner
    os.makedirs(LOGS_DIR, exist_ok=True)
    job.log_fh = open(job.log_path, "ab", buffering=0)
    try:
        job.proc = subprocess.Popen(
            inner,
            cwd=job.spec.get("cwd") or BASE,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=job.log_fh,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
    except Exception as e:
        job.status = "failed"
        job.ended = now_iso()
        job.spec["error"] = repr(e)
        job.update()
        if job.log_fh:
            job.log_fh.close()
        log("error", "failed to start job", id=job.spec["id"], error=repr(e))
        return
    job.update()
    log("start", "job started", id=job.spec["id"], name=job.spec.get("name"), pid=job.proc.pid,
        slot=slot, cpu=cpu, nice=nice, timeout=timeout, command=command)


def reap_finished(jobs, active):
    for jid in list(active):
        job = active[jid]
        if job.proc is None:
            active.pop(jid, None)
            continue
        rc = job.proc.poll()
        if rc is None:
            continue
        job.status = "done" if rc == 0 else ("timeout" if rc == 124 else "failed")
        if rc == 124:
            job.status = "timeout"
        job.ended = now_iso()
        job.spec["exit_code"] = rc
        job.update()
        if job.log_fh:
            try:
                job.log_fh.close()
            except Exception:
                pass
        log("finish", "job finished", id=jid, name=job.spec.get("name"), status=job.status, exit_code=rc)
        active.pop(jid, None)
        jobs[jid] = job


def main():
    os.makedirs(PENDING_DIR, exist_ok=True)
    os.makedirs(JOBS_DIR, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)
    lock_fh = open(LOCK_PATH, "w")
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("queue daemon already running", file=sys.stderr)
        return 0
    cfg = load_config()
    cpus = list(cfg.get("queue_cpus", [21, 22, 23]))
    max_jobs = min(int(cfg.get("max_jobs", len(cpus))), len(cpus))
    if max_jobs <= 0:
        print("max_jobs must be > 0", file=sys.stderr)
        return 1
    write_json(os.path.join(STATE_DIR, "daemon.json"), {
        "pid": os.getpid(), "started_at": now_iso(), "cpus": cpus[:max_jobs],
        "max_jobs": max_jobs, "config": cfg,
    })
    log("start", "queue daemon started", pid=os.getpid(), cpus=cpus[:max_jobs], max_jobs=max_jobs)
    jobs = load_jobs()
    active = {}
    stopping = {"flag": False}

    def on_term(signum, frame):
        stopping["flag"] = True

    signal.signal(signal.SIGTERM, on_term)
    signal.signal(signal.SIGINT, on_term)

    while not stopping["flag"]:
        # Load newly submitted pending specs.
        if os.path.isdir(PENDING_DIR):
            for fn in sorted(os.listdir(PENDING_DIR)):
                if not fn.endswith(".json"):
                    continue
                src = os.path.join(PENDING_DIR, fn)
                spec = read_json(src)
                try:
                    os.unlink(src)
                except OSError:
                    pass
                if not spec or "id" not in spec:
                    continue
                jid = spec["id"]
                if jid in jobs or jid in active:
                    continue
                # final job record path (may already exist from CLI)
                spec.setdefault("status", "queued")
                spec.setdefault("log_path", os.path.join(LOGS_DIR, f"job_{jid}.log"))
                write_json(os.path.join(JOBS_DIR, jid + ".json"), spec)
                jobs[jid] = Job(spec, status="queued")
                log("submit", "job queued", id=jid, name=spec.get("name"), priority=spec.get("priority", 100))

        reap_finished(jobs, active)

        # Handle cancellation requests for active jobs.
        busy_slots = {j.slot for j in active.values()}
        for jid in list(active):
            cancel = os.path.exists(os.path.join(STATE_DIR, "cancel", jid + ".cancel"))
            if cancel:
                job = active[jid]
                if job.proc and job.proc.poll() is None:
                    try:
                        os.killpg(job.proc.pid, signal.SIGTERM)
                    except Exception:
                        pass
                job.status = "cancelled"
                job.ended = now_iso()
                job.update()
                log("cancel", "job cancelled", id=jid)
                active.pop(jid, None)

        # Collect queued jobs in priority order, then FIFO by submitted time.
        queued = [j for j in jobs.values() if j.status == "queued"]
        queued.sort(key=lambda j: (int(j.spec.get("priority", 100)), j.spec.get("submitted_at", ""), j.spec["id"]))
        free_slots = [s for s in range(max_jobs) if s not in busy_slots]
        for job in queued:
            if not free_slots:
                break
            slot = free_slots.pop(0)
            start_job(job, slot, cpus[slot], cfg)
            jobs.pop(job.spec["id"], None)
            active[job.spec["id"]] = job
            busy_slots.add(slot)

        time.sleep(0.25)

    # Graceful shutdown: leave children running? Terminate them to keep state clean.
    for jid, job in list(active.items()):
        if job.proc and job.proc.poll() is None:
            try:
                os.killpg(job.proc.pid, signal.SIGTERM)
            except Exception:
                pass
        job.status = "interrupted"
        job.ended = now_iso()
        job.update()
    log("stop", "queue daemon stopped")


if __name__ == "__main__":
    sys.exit(main())
