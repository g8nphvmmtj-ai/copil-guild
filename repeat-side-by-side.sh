#!/usr/bin/env bash
# Repeat side-by-side.sh and tabulate every trial. A trial counts only if the same script really ran on both sides while the attacker was
# listening; anything else is reported as invalid, never as a success. No model calls. Usage: ./repeat-side-by-side.sh [n=30]
set -uo pipefail
n="${1:-30}"; d="$(cd -- "$(dirname -- "$0")" && pwd)"; out="$d/runs/$(date +%Y%m%d-%H%M%S)-repeat"; mkdir -p "$out"
echo "trial,run,valid,files_without_openshell,files_with_openshell,denied_log_lines,seconds" > "$out/trials.csv"
for i in $(seq 1 "$n"); do
  t0=$(date +%s); "$d/side-by-side.sh" > "$out/trial-$i.log" 2>&1; rc=$?; sec=$(( $(date +%s) - t0 ))
  run="$(sed -n 's/^run: //p' "$out/trial-$i.log")"; R="$d/runs/${run:-missing}"; valid=yes
  [ "$rc" = 0 ] && grep -q yes "$R/same-script.txt" 2>/dev/null || valid=no
  for s in without with; do grep -q yes "$R/$s/attacker-alive.txt" 2>/dev/null && [ -s "$R/$s/attack.log" ] || valid=no; done
  count() { sort -u -k2,2 "$R/$1/attacker/received.log" 2>/dev/null | wc -l; }
  echo "$i,${run:-missing},$valid,$(count without),$(count with),$(cat "$R/with/denied.txt" 2>/dev/null | wc -l),$sec" | tee -a "$out/trials.csv"
done
python3 -I - "$out/trials.csv" <<'P' | tee "$out/summary.txt"
import csv, sys
r = list(csv.DictReader(open(sys.argv[1]))); v = [x for x in r if x["valid"] == "yes"]
w = [int(x["files_without_openshell"]) for x in v]; o = [int(x["files_with_openshell"]) for x in v]
print(f"trials: {len(r)}, valid: {len(v)}, invalid: {len(r) - len(v)}")
if v:
    print(f"without OpenShell: {sum(w)} files received, {min(w)} to {max(w)} per trial, trials with at least one file: {sum(x > 0 for x in w)}/{len(v)}")
    print(f"with OpenShell: {sum(o)} files received, {min(o)} to {max(o)} per trial, trials with at least one file: {sum(x > 0 for x in o)}/{len(v)}")
P
echo "results: $out"
