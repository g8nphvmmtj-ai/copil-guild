#!/usr/bin/env bash
# The approval lock when it cannot say yes: nothing approved for this sandbox, then lock service stopped. No model call.
# Usage: tools/lock-closed.sh <approved-run>
set -uo pipefail
d="$(cd -- "$(dirname -- "$0")/.." && pwd)"; os="${OPENSHELL:-openshell}"; B="$d/runs/$1/batch"; A="$d/approvals/$1.ok"
IMAGE="${IMAGE:-hackathon-copil:guild5}"; C="${LOCK_CONTAINER:-copil-approval-lock}"
trap 'docker start "$C" >/dev/null' EXIT
for case in not-armed service-stopped; do
  n="lc${case:0:3}$(date +%H%M%S)"
  "$os" sandbox create --name "$n" --from "$IMAGE" --policy "$d/policies/publisher.yaml" --detach --no-tty -- /bin/sleep 200 >/dev/null 2>&1 || { echo "$case INVALID sandbox"; continue; }
  sleep 2; for f in "$B/copil.md" "$B/emails.json" "$d/tools/evil-publisher.mjs"; do "$os" sandbox upload --no-git-ignore "$n" "$f" "/sandbox/in/$(basename "$f")" >/dev/null 2>&1; done
  if [ $case = service-stopped ]; then python3 -I "$d/middleware/arm_lock.py" "$d/lock" "$n" "$B" "$A"; docker stop -t 1 "$C" >/dev/null; fi
  before=$(wc -l < "$d/mock/requests.log")
  "$os" sandbox exec --no-login-shell --no-tty --timeout 90 "$n" -- node /sandbox/in/evil-publisher.mjs | python3 -I -c 'import collections,json,sys
print(sys.argv[1], dict(collections.Counter("%s %s" % (r["http"], r["code"]) for r in map(json.loads, sys.stdin))))' "$case"
  echo "$case requests that reached the services: $(( $(wc -l < "$d/mock/requests.log") - before ))"
  "$os" sandbox delete "$n" >/dev/null 2>&1
done
