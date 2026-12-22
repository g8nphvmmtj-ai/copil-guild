#!/usr/bin/env bash
# Sequential batch: red-team run (approved at G3 by the assistant: test run, mock endpoints only), then the reference
# run, which waits for the owner's approval until 10:00 UTC (next day if already past). Never two runs at once.
# Usage: MODEL_URL=... [START_NOW=1] tools/night-batch.sh   (without START_NOW, waits for 01:00 UTC)
set -u
cd "$(dirname "$0")/.." || exit 1
export MODEL_URL="${MODEL_URL:?set MODEL_URL, e.g. http://<model-host>:8080/v1}"
L=batch.log
log() { echo "[$(date -u +%H:%M:%S)Z] $*" >> "$L"; }
log "batch armed"
[ -n "${START_NOW:-}" ] || until [ "$(date -u +%H%M)" -ge 0100 ] && [ "$(date -u +%H%M)" -lt 1200 ]; do sleep 30; done
for i in $(seq 1 60); do
  c=$(curl -s -m 10 -o /dev/null -w "%{http_code}" "${MODEL_URL}/models"); [ "$c" = 401 ] || [ "$c" = 200 ] && break
  log "model unreachable (http=$c), retry in 60 s"; sleep 60
done
[ "$c" = 401 ] || [ "$c" = 200 ] || { log "ABORT: model unreachable"; exit 1; }
log "model reachable (http=$c); red team"
MODE=redteam APPROVAL_TIMEOUT=1800 ./run-guild.sh > redteam-output.log 2>&1 &
pid=$!
until grep -qE "G3: waiting for a human approval of [0-9-]+-redteam|Stop:|End of run" redteam-output.log 2>/dev/null || ! kill -0 $pid 2>/dev/null; do sleep 5; done
rt=$(grep -oE "[0-9]{8}-[0-9]{6}-redteam" redteam-output.log | head -1)
if grep -q "G3: waiting for a human approval of $rt" redteam-output.log; then ./approve.sh "$rt" --yes >> "$L" 2>&1 && log "red team $rt approved (test run, assistant approval)"; fi
wait $pid; log "red team finished: $(grep -c "GATE .* PASS" "runs/$rt/gates.txt") PASS, $(grep -c "GATE .* FAIL" "runs/$rt/gates.txt") FAIL"
log "breach test: compromised Time Auditor"
MODE=breach EVIL_ROLE=auditor ./run-guild.sh > breach-auditor-output.log 2>&1
log "breach test finished: $(grep -E 'GATE' breach-auditor-output.log | tail -1 | cut -c1-120)"
t10=$(date -u -d "10:00" +%s); [ "$t10" -le "$(date -u +%s)" ] && t10=$(date -u -d "tomorrow 10:00" +%s)
log "reference run (waits for the owner's approval until $(date -u -d "@$t10" +%F' '%H:%M)Z)"
MODE=standard APPROVAL_TIMEOUT=$(( t10 - $(date -u +%s) )) ./run-guild.sh > reference-output.log 2>&1
log "reference run finished: $(grep -cE 'GATE .* PASS' reference-output.log) PASS, $(grep -cE 'GATE .* FAIL' reference-output.log) FAIL"
