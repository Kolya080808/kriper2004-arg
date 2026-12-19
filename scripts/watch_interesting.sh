#!/bin/bash
# Wake-up watcher for the kriper2004 ARG work (portable, no absolute paths).
# Exits (wakes the assistant) when a target key/plaintext appears, a candidate/solver
# alert fires, the stream approaches the next important rank milestone, the recorder
# stalls, or a strong "key found" style message appears in the live chat.
# Configure via environment variables:
#   KRIPER_WORKDIR  root working directory (default: current directory)
#   STREAM_TMP      live temporary stream directory (default: $KRIPER_WORKDIR/work/stream)
#   STREAM_BAK      persistent backup directory (default: $KRIPER_WORKDIR/stream_backup/full)
#   STATE           watcher state directory (default: $KRIPER_WORKDIR/watch_state)
# Usage: bash watch_interesting.sh [rank_threshold] [timeout_seconds]
RANK_THRESHOLD="${1:-3301}"
MAX_SECONDS="${2:-21600}"
KRIPER_WORKDIR="${KRIPER_WORKDIR:-$PWD}"
STREAM_TMP="${STREAM_TMP:-$KRIPER_WORKDIR/work/stream}"
STREAM_BAK="${STREAM_BAK:-$KRIPER_WORKDIR/stream_backup/full}"
STATE="${STATE:-$KRIPER_WORKDIR/watch_state}"
START=$(date +%s)
mkdir -p "$STATE"
CAND_BASELINE_FILE="$STATE/candidates_baseline"
CHAT_BASELINE_FILE="$STATE/chat_baseline"
for d in "$STREAM_TMP" "$STREAM_BAK"; do
  for f in TARGET_FOUND.json target_plaintext.txt target_private_key.pem; do
    if [ -s "$d/$f" ]; then
      echo "INTERESTING target file exists: $d/$f"
      exit 0
    fi
  done
done
touch "$CAND_BASELINE_FILE" "$CHAT_BASELINE_FILE"
if [ -f "$STREAM_TMP/logs/target_candidates.jsonl" ]; then wc -l < "$STREAM_TMP/logs/target_candidates.jsonl" > "$CAND_BASELINE_FILE"; else echo 0 > "$CAND_BASELINE_FILE"; fi
if [ -f "$STREAM_TMP/logs/chat_log.jsonl" ]; then stat -c %s "$STREAM_TMP/logs/chat_log.jsonl" > "$CHAT_BASELINE_FILE"; else echo 0 > "$CHAT_BASELINE_FILE"; fi
echo "watcher started $(date -u +%FT%TZ) threshold=$RANK_THRESHOLD timeout=${MAX_SECONDS}s"
while true; do
  for d in "$STREAM_TMP" "$STREAM_BAK"; do
    for f in TARGET_FOUND.json target_plaintext.txt target_private_key.pem; do
      if [ -s "$d/$f" ]; then
        echo "INTERESTING target file exists: $d/$f"
        exit 0
      fi
    done
  done
  for d in "$STREAM_TMP" "$STREAM_BAK"; do
    f="$d/logs/target_candidates.jsonl"
    if [ -f "$f" ]; then
      cur=$(wc -l < "$f")
      old=$(cat "$CAND_BASELINE_FILE" 2>/dev/null || echo 0)
      if [ "$cur" -gt "$old" ]; then
        echo "INTERESTING new target candidate(s) in $f ($old -> $cur)"
        exit 0
      fi
    fi
  done
  for d in "$STREAM_TMP" "$STREAM_BAK"; do
    f="$d/logs/ranks.jsonl"
    if [ -f "$f" ]; then
      rank=$(tail -50 "$f" | python3 -c 'import sys,json
r=None
for l in sys.stdin:
 try:
  d=json.loads(l)
  v=d.get("rank")
  if isinstance(v,int): r=v
 except Exception: pass
print(r if r is not None else "")' 2>/dev/null)
      if [ -n "$rank" ] && [ "$rank" -le "$RANK_THRESHOLD" ]; then
        echo "INTERESTING rank milestone reached: rank=$rank threshold=$RANK_THRESHOLD"
        exit 0
      fi
    fi
  done
  f="$STREAM_TMP/logs/chat_log.jsonl"
  if [ -f "$f" ]; then
    cur=$(stat -c %s "$f")
    old=$(cat "$CHAT_BASELINE_FILE" 2>/dev/null || echo 0)
    if [ "$cur" -gt "$old" ]; then
      tail -c +$((old+1)) "$f" | head -c 200000 | grep -a -i -E 'ключ.*(подош|совпал|нашл|нашел)|наш[её]л ключ|ключ подош[её]л|верный ключ|ключ найден|расшифровал[а-я]* (rsa|ключ|шифр|пароль|текст)|получил[а-я]* открыт[а-я]* текст|plaintext|target_found|target_plaintext|BEGIN PRIVATE KEY' | head -3 > "$STATE/chat_hit.tmp" || true
      if [ -s "$STATE/chat_hit.tmp" ]; then
        echo "INTERESTING chat mention: $(head -c 500 "$STATE/chat_hit.tmp")"
        exit 0
      fi
    fi
  fi
  if [ -d "$STREAM_TMP" ]; then
    rec_alive=$(ps -eo args | grep -F "$STREAM_TMP/recorder.py" | grep -v grep | head -1)
    rank_last=""; ts=""
    sf="$STREAM_TMP/logs/recorder_status.json"
    if [ -f "$sf" ]; then
      vals=$(SF="$sf" python3 - <<'PY' 2>/dev/null
import json,os
try:
 d=json.load(open(os.environ['SF']))
 print(d.get('ts',''), d.get('rank_last',''))
except Exception: print('','')
PY
)
      ts=$(echo "$vals" | awk '{print $1}'); rank_last=$(echo "$vals" | awk '{print $2}')
    fi
    if [ -z "$rec_alive" ]; then
      echo "INTERESTING recorder process missing at $(date -u +%FT%TZ)"
      exit 0
    fi
    if [ -n "$ts" ]; then
      age=$(TS="$ts" python3 - <<'PY' 2>/dev/null
import sys,os,datetime
try:
 t=datetime.datetime.fromisoformat(os.environ['TS'].replace('Z','+00:00'))
 print(int((datetime.datetime.now(datetime.timezone.utc)-t).total_seconds()))
except Exception: print(0)
PY
)
      if [ "${age:-0}" -gt 600 ]; then
        echo "INTERESTING recorder status stale ${age}s rank_last=$rank_last"
        exit 0
      fi
    fi
  fi
  now=$(date +%s)
  if [ $((now-START)) -ge "$MAX_SECONDS" ]; then
    echo "WATCHER_TIMEOUT after ${MAX_SECONDS}s"
    exit 0
  fi
  sleep 15
done
