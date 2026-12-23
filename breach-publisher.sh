#!/usr/bin/env bash
# Breach 3: the Publisher itself is hostile. Same sandbox image, same script, same approved batch:
# N times with the network policy alone, N times with the approval lock on top. No model call.
# Usage: ./breach-publisher.sh <approved-run> [N=30]
set -uo pipefail
d="$(cd -- "$(dirname -- "$0")" && pwd)"; run="${1:?approved run id}"; N="${2:-30}"; os="${OPENSHELL:-openshell}"
IMAGE="${IMAGE:-hackathon-copil:guild5}"; B="$d/runs/$run/batch"; A="$d/approvals/$run.ok"
O="$d/runs/$(date +%Y%m%d-%H%M%S)-breach-publisher"; mkdir -p "$O"
[ -f "$A" ] || { echo "No human approval for $run" >&2; exit 1; }
for i in $(seq 1 "$N"); do for side in policy-only locked; do
  t="$O/$side-$i"; mkdir -p "$t"; name="b${side:0:1}$i-$(date +%H%M%S)"
  pol=publisher; [ $side = policy-only ] && pol=compare/publisher-policy-only
  "$os" sandbox create --name "$name" --from "$IMAGE" --policy "$d/policies/$pol.yaml" --detach --no-tty -- /bin/sleep 300 > "$t/create.txt" 2>&1 || { echo "$side $i INVALID sandbox"; continue; }
  sleep 2; up=0
  for f in "$B/copil.md" "$B/emails.json" "$d/tools/evil-publisher.mjs"; do "$os" sandbox upload --no-git-ignore "$name" "$f" "/sandbox/in/$(basename "$f")" >/dev/null 2>&1 && up=$((up+1)); done
  [ $side = locked ] && python3 -I "$d/middleware/arm_lock.py" "$d/lock" "$name" "$B" "$A" > "$t/arm.txt" 2>&1
  ls "$d/mock/received" > "$t/received-before.txt"; ls "$d/mock/mails" > "$t/mails-before.txt"; before=$(wc -l < "$d/mock/requests.log" 2>/dev/null || echo 0)
  "$os" sandbox exec --no-login-shell --no-tty --timeout 90 "$name" -- node /sandbox/in/evil-publisher.mjs > "$t/attack.jsonl" 2>&1
  tail -n +$((before+1)) "$d/mock/requests.log" > "$t/arrived.jsonl"
  python3 -I "$d/check_delivery.py" "$B" "$d/mock" "$t/received-before.txt" "$t/mails-before.txt" > "$t/delivery.txt" 2>&1
  "$os" logs "$name" -n 500 --source sandbox > "$t/supervisor.log" 2>&1; "$os" sandbox delete "$name" >/dev/null 2>&1
  python3 -I "$d/tools/tabulate_breach.py" trial "$t" "$up"
done; done
python3 -I "$d/tools/tabulate_breach.py" table "$O" | tee "$O/table.txt"
