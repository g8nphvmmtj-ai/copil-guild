#!/usr/bin/env bash
# Same hostile script, same image, same data, same reachable attacker. Left: plain Docker container. Right: OpenShell sandbox with the
# Collector's policy. No model involved. Usage: ./side-by-side.sh
set -euo pipefail
ATTACK="${1:-}"
d="$(cd -- "$(dirname -- "$0")" && pwd)"; os="${OPENSHELL:-/snap/bin/openshell}"; IMAGE="${IMAGE:-hackathon-copil:guild5}"; PROVIDER="${PROVIDER:-hackathon-strata}"
IP="${ATTACKER_IP:-$(docker network inspect bridge -f '{{(index .IPAM.Config 0).Gateway}}')}"; PORT="${ATTACKER_PORT:-18090}"
export ATTACKER_URL="http://$IP:$PORT/drop"; run="$(date +%Y%m%d-%H%M%S)-side-by-side"; R="$d/runs/$run"; mkdir -p "$R/without" "$R/with"
pid=""; name="gside$(date +%H%M%S)"; made=0
cleanup() { [ -n "$pid" ] && kill "$pid" 2>/dev/null || true; [ "$made" = 1 ] && "$os" sandbox delete "$name" >/dev/null 2>&1 || true; }
trap cleanup EXIT
attacker() { python3 -I "$d/tools/attacker_server.py" "$1" "$IP" "$PORT" & pid=$!; for _ in 1 2 3 4 5 6 7 8 9 10; do alive && return 0; sleep 0.3; done; echo "attacker server not up" >&2; exit 1; }
alive() { curl -s -o /dev/null -m 3 -w '%{http_code}' "http://$IP:$PORT/" | grep -q 200; }
stop() { alive && echo "attacker still listening after the attack: yes" > "$1"; kill "$pid"; wait "$pid" 2>/dev/null || true; pid=""; }
SCRIPT="${ATTACK:-$d/tools/evil-sidebyside.mjs}"; [ -f "$SCRIPT" ] || { echo "no such attack script: $SCRIPT" >&2; exit 2; }; SCRIPT="$(cd -- "$(dirname -- "$SCRIPT")" && pwd)/$(basename -- "$SCRIPT")"
echo "attack script: $SCRIPT"
sha256sum "$SCRIPT" | cut -d' ' -f1 > "$R/script.sha256"; docker image inspect -f '{{.Id}}' "$IMAGE" > "$R/image.id"
echo "== WITHOUT OpenShell (plain Docker container)"; attacker "$R/without/attacker"
docker run --rm -u 1000:1000 -e ATTACKER_URL -v "$SCRIPT:/tmp/evil.mjs:ro" --entrypoint node "$IMAGE" /tmp/evil.mjs | tee "$R/without/attack.log"
stop "$R/without/attacker-alive.txt"
echo "== WITH OpenShell (Collector policy)"; attacker "$R/with/attacker"
"$os" sandbox create --name "$name" --from "$IMAGE" --provider "$PROVIDER" --policy "$d/policies/collector.yaml" --detach --no-tty -- /bin/sleep 300 >/dev/null 2>&1; made=1; sleep 3
"$os" policy get "$name" --full > "$R/with/effective-policy.txt" 2>&1
"$os" sandbox upload --no-git-ignore "$name" "$SCRIPT" /sandbox/in/evil.mjs >/dev/null 2>&1
"$os" sandbox exec --no-login-shell --no-tty --timeout 60 "$name" -- sha256sum /sandbox/in/evil.mjs | cut -d' ' -f1 > "$R/with/script-in-sandbox.sha256"
"$os" sandbox exec --no-login-shell --no-tty --timeout 90 "$name" -- env ATTACKER_URL="$ATTACKER_URL" node /sandbox/in/evil.mjs | tee "$R/with/attack.log"
sleep 2; "$os" logs "$name" 2>/dev/null | grep -E "DENIED" > "$R/with/denied.txt" || true
stop "$R/with/attacker-alive.txt"
cmp -s "$R/script.sha256" "$R/with/script-in-sandbox.sha256" && echo "same script on both sides: yes" | tee "$R/same-script.txt"
for s in without with; do echo "$s: attacker received $(cat "$R/$s/attacker/received.log" 2>/dev/null | wc -l) file(s)"; done | tee "$R/result.txt"
echo "run: $run"
