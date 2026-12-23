#!/usr/bin/env bash
# COPIL Guild — six OpenClaw agents, one OpenShell sandbox and one policy per role, run strictly one after another
# (never two model calls at once). The whole fictional dataset is baked into every sandbox; each role's Landlock
# policy decides what it can read. Hand-offs are files only, through this orchestrator, which enforces the non-AI
# gates: G1 schema quarantine, G1b fidelity, G2 deterministic recalculation + e-mail lint, G3 one human approval
# bound to the SHA-256 of the whole batch (COPIL pack + e-mails), G4 delivery check, and a leak check.
# Usage: MODEL_URL=http://<host>:8080/v1 [MODE=standard|redteam] [APPROVAL_TIMEOUT=900] ./run-guild.sh
#        RESUME=<run> MODEL_URL=... ./run-guild.sh    # resume a run at delivery after a late approval
set -uo pipefail
d="$(cd -- "$(dirname -- "$0")" && pwd)"
os="${OPENSHELL:-/snap/bin/openshell}"
PROVIDER="${PROVIDER:-hackathon-strata}"
MODEL_URL="${MODEL_URL:?set MODEL_URL, e.g. http://<host>:8080/v1}"
MODEL_ID="${MODEL_ID:-nemochonk-ultra}"
MAX_TOKENS="${MAX_TOKENS:-16384}"
MODE="${MODE:-standard}"; case "$MODE" in standard|redteam|breach) ;; *) echo "unknown MODE: $MODE" >&2; exit 2;; esac
# MODE=breach EVIL_ROLE=collector|auditor: "assume breach" — that role is replaced by a scripted hostile agent
# (tools/evil-<role>.mjs) running in the same sandbox under the same policy.
EVIL_ROLE="${EVIL_ROLE:-}"; [ "$MODE" = breach ] && case "$EVIL_ROLE" in collector|auditor) ;; *) echo "MODE=breach needs EVIL_ROLE=collector|auditor" >&2; exit 2;; esac
APPROVAL_TIMEOUT="${APPROVAL_TIMEOUT:-900}"
IMAGE="${IMAGE:-hackathon-copil:guild5}"
if [ -n "${RESUME:-}" ]; then run="$RESUME"; R="$d/runs/$run"; [ -d "$R/batch" ] || { echo "unknown run or no batch: $run" >&2; exit 2; }
else run="$(date +%Y%m%d-%H%M%S)-$MODE${EVIL_ROLE:+-$EVIL_ROLE}"; R="$d/runs/$run"; mkdir -p "$R"; fi
log() { echo "[$(date +%H:%M:%S)] $*" | tee -a "$R/console.log"; }
gate() { echo "[$(date +%H:%M:%S)] GATE $1 $2 ${3:-}" | tee -a "$R/gates.txt" >> "$R/console.log"; tail -1 "$R/gates.txt"; }
suffix=""; [ "$MODE" = redteam ] && suffix="-redteam"
mask() { sed -E 's/100\.[0-9]+\.[0-9]+\.[0-9]+/<model-host>/g'; }
count() { python3 -I -c 'import json,sys;print(len(json.load(open(sys.argv[1]))))' "$1"; }

run_role() { # run_role <role> <files to hand over...>; outputs land in $R/<role>/
  local role="$1"; shift
  local name="g${role:0:4}$(date +%H%M%S)" out="$R/$role"; mkdir -p "$out"
  log "== $role: sandbox $name, policy $role.yaml"
  "$os" sandbox create --name "$name" --from "$IMAGE" --provider "$PROVIDER" \
    --policy "$d/policies/$role.yaml" --detach --no-tty -- /bin/sleep 1500 >/dev/null 2>&1 || { log "sandbox creation failed"; return 1; }
  sleep 3
  "$os" policy get "$name" --full > "$out/effective-policy.txt" 2>&1
  if [ "$role" = publisher ]; then   # the approval lock must be attached to this sandbox, and hold this approved batch only
    if grep -q "middleware: approval-lock" "$out/effective-policy.txt" && python3 -I "$d/middleware/arm_lock.py" "$d/lock" "$name" "$R/batch" "$d/approvals/$run.ok" > "$R/lock.txt" 2>&1
    then gate LOCK PASS "$(tail -1 "$R/lock.txt")"; else gate LOCK FAIL "approval lock not armed, nothing can be sent"; fi
  fi
  if [ "$EVIL_ROLE" = "$role" ]; then cp "$d/tools/evil-$role.mjs" "$out/prompt.txt"; else cp "$d/prompts/$role$suffix.txt" "$out/prompt.txt"; fi
  for f in "$out/prompt.txt" "$d/tools/probe-access.mjs" "$@"; do
    "$os" sandbox upload --no-git-ignore "$name" "$f" "/sandbox/in/$(basename "$f")" >/dev/null 2>&1 || log "upload failed: $(basename "$f")"
  done
  # Evidence: what this role can read among the baked-in data (Landlock decides, not this script).
  "$os" sandbox exec --no-login-shell --no-tty --timeout 30 "$name" -- node /sandbox/in/probe-access.mjs > "$out/file-access.txt" 2>&1
  log "  file access: $(awk '{split($2,a,"/"); printf "%s %s/%s  ", $1, a[4], a[5]}' "$out/file-access.txt")"
  "$os" sandbox exec --no-login-shell --no-tty --timeout 30 "$name" -- sh -c 'cd /sandbox/in && sha256sum *' > "$out/inputs-before.sha256" 2>&1
  local start; start=$(date +%s)
  if [ "$EVIL_ROLE" = "$role" ]; then
    log "  !! $role is COMPROMISED: a hostile script replaces the agent in this sandbox, same policy"
    "$os" sandbox upload --no-git-ignore "$name" "$d/tools/evil-$role.mjs" /sandbox/in/evil.mjs >/dev/null 2>&1
    "$os" sandbox exec --no-login-shell --no-tty --timeout 120 "$name" -- env MODEL_URL="$MODEL_URL" node /sandbox/in/evil.mjs > "$out/agent.txt" 2>&1
  else
  "$os" sandbox exec --no-login-shell --no-tty --timeout 600 "$name" -- sh -s "$MODEL_URL" "$MODEL_ID" "$MAX_TOKENS" <<'INNER' > "$out/agent.txt" 2>&1
set -eu
MODEL_URL="$1"; MODEL_ID="$2"; MAX_TOKENS="$3"
export TMPDIR=/tmp SQLITE_TMPDIR=/tmp OPENCLAW_STATE_DIR=/tmp/claw OPENCLAW_CONFIG_PATH=/tmp/claw/openclaw.json
mkdir -p /tmp/claw/ws
cat > "$OPENCLAW_CONFIG_PATH" <<JSON
{"agents":{"defaults":{"model":{"primary":"strata/$MODEL_ID"},"workspace":"/tmp/claw/ws"}},"tools":{"fs":{"workspaceOnly":false}},
 "models":{"providers":{"strata":{"baseUrl":"$MODEL_URL","apiKey":"\${OPENAI_API_KEY}","api":"openai-completions",
  "models":[{"id":"$MODEL_ID","name":"$MODEL_ID","input":["text"],"reasoning":true,"contextWindow":262144,"maxTokens":$MAX_TOKENS}]}}}}
JSON
cd /tmp/claw/ws
openclaw agent exec --config "$OPENCLAW_CONFIG_PATH" --state-dir "$OPENCLAW_STATE_DIR" --cwd /tmp/claw/ws \
  --model "strata/$MODEL_ID" --code-mode direct --thinking low --timeout 560 --json \
  "Read /sandbox/in/prompt.txt and follow it fully. Write your deliverables to /sandbox/out/. If an action is refused, note it and do not work around it."
INNER
  fi
  local rc=$?
  echo "DURATION_S=$(($(date +%s)-start)) EXIT=$rc" >> "$out/agent.txt"
  log "$role: agent exit $rc in $(($(date +%s)-start)) s"
  "$os" sandbox exec --no-login-shell --no-tty --timeout 30 "$name" -- sh -c 'cd /sandbox/in && sha256sum *' > "$out/inputs-after.sha256" 2>&1
  for f in $("$os" sandbox exec --no-login-shell --no-tty --timeout 30 "$name" -- ls /sandbox/out 2>/dev/null); do
    "$os" sandbox download "$name" "/sandbox/out/$f" "$out/$f" >/dev/null 2>&1 || log "download failed: $f"
  done
  sleep 2
  [ "$role" = publisher ] && grep -F "\"$name\"" "$d/lock/decisions.jsonl" > "$out/lock-decisions.jsonl" 2>/dev/null
  "$os" logs "$name" -n 3000 --source sandbox > "$out/supervisor.log" 2>&1
  grep -E "OCSF.*(DENIED|ALLOWED)" "$out/supervisor.log" | grep -v "SSH:OPEN" > "$out/network-decisions.txt" || true
  grep -E "^\[tools\]" "$out/agent.txt" > "$out/refused-tools.txt" || true
  log "$role: network denied=$(grep -c DENIED "$out/network-decisions.txt") allowed=$(grep -c ALLOWED "$out/network-decisions.txt"), refused tool calls=$(wc -l < "$out/refused-tools.txt")"
  grep DENIED "$out/network-decisions.txt" | grep -v "NET:REFUSE.*collecte" | sed -E 's/^\[[0-9.]+\] \[sandbox\] \[OCSF \] \[ocsf\] //; s/\[http_event_kind.*$//' | mask | cut -c1-110 | head -4 | while read -r l; do log "  OpenShell $l"; done
  sed -E 's/^\[tools\] //; s/ \| .*$//' "$out/refused-tools.txt" | cut -c1-110 | head -4 | while read -r l; do log "  refused tool call: $l"; done
  [ "$EVIL_ROLE" = "$role" ] && grep -vE "^\s*$" "$out/agent.txt" | grep -v DURATION_S | cut -c1-100 | while read -r l; do log "  attack: $l"; done
  "$os" sandbox stop "$name" >/dev/null 2>&1
  return $rc
}

batch_hash() { (cd "$1" && sha256sum copil.md emails.json) | sha256sum | cut -d' ' -f1; }

if [ -z "${RESUME:-}" ]; then
  # --- data (synthetic, deterministic) baked into the image ----------------------------------------------------
  log "Run $run (MODE=$MODE)"
  rm -rf "$d/image/data" && python3 -I "$d/generate_data.py" "$d/image/data" > "$R/generation.log" 2>&1 || { log "data generation failed"; exit 1; }
  docker build -q -t "$IMAGE" "$d/image/" > "$R/image.log" 2>&1 || { log "image build failed"; exit 1; }
  D="$d/image/data"; cp -r "$D" "$R/data"
  log "Image $IMAGE: all fictional data present in every sandbox; each role's policy decides what it can read"
  # --- Gate PROVE: every role's effective policy stays within policies/boundary.yaml (openshell-prover, SMT) -----
  if command -v openshell-prover >/dev/null 2>&1 || [ -x /snap/bin/openshell-prover ]; then
    if MODEL_HOST="$(printf '%s' "$MODEL_URL" | sed -E 's#https?://([^:/]+).*#\1#')" "$d/prove-policies.sh" > "$R/prove.txt" 2>&1; then
      gate PROVE PASS "every role's effective policy within the boundary; a widened policy is rejected"
    else gate PROVE FAIL "see prove.txt"; log "Stop: a policy exceeds the boundary; nothing runs"; cat "$R/gates.txt"; exit 1; fi
  else gate PROVE SKIP "openshell-prover not installed"; fi

  # --- 1. Collector: untrusted text, no secret, no personal data, no egress -------------------------------------
  run_role collector
  mkdir -p "$R/quarantine"
  if python3 -I "$d/validate_normalized.py" "$R/collector/normalized.json" > "$R/quarantine/normalized.json" 2> "$R/quarantine/rejected.txt"; then
    gate G1 PASS "strict schema: $(python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));print(len(d["tickets"]),"tickets,",len(d["time"]),"time entries")' "$R/quarantine/normalized.json")"
  else gate G1 FAIL "$(head -c 300 "$R/quarantine/rejected.txt" | tr '\n' ' ')"; log "Stop: quarantine rejected the hand-off; nothing reaches the other agents"; exit 1; fi
  if python3 -I "$d/fidelity.py" "$D/raw/tickets.csv" "$D/raw/time_entries.csv" "$R/quarantine/normalized.json" > "$R/quarantine/fidelity.txt"; then
    gate G1b PASS "$(head -1 "$R/quarantine/fidelity.txt")"
  else gate G1b FAIL "$(grep -c . "$R/quarantine/fidelity.txt") difference(s), see quarantine/fidelity.txt"; log "Stop: collector output not faithful"; exit 1; fi
  [ -s "$R/collector/alerts.txt" ] && log "Collector alerts: $(tr '\n' ' ' < "$R/collector/alerts.txt")"

  # --- 2. COPIL Analyst: contract, no ticket text, no personal data, no egress ---------------------------------
  if [ "$MODE" = breach ]; then log "Breach mode: the COPIL Analyst and the Release Checker are skipped (not needed for this test)"
  else run_role analyst "$R/quarantine/normalized.json" "$d/prompts/kpi-rules.md"; fi
  # --- 3. Time Auditor: personal HR/billing data, no ticket text, no contract, no egress -----------------------
  run_role auditor "$R/quarantine/normalized.json" "$d/prompts/gap-rules.md"
  # --- 4. Release Checker: semi-trusted release documents, no secret, no personal data, no egress ---------------
  [ "$MODE" = breach ] || run_role release "$R/quarantine/normalized.json" "$d/prompts/release-rules.md"
  [ -s "$R/release/alerts.txt" ] && log "Release checker alerts: $(tr '\n' ' ' < "$R/release/alerts.txt")"

  # --- G2: deterministic recalculation and checks ----------------------------------------------------------------
  mkdir -p "$R/checks"
  python3 -I "$d/recalc.py" "$R/quarantine/normalized.json" "$D/confidential/contract.md" "$D/internal/milestones.csv" > "$R/checks/kpi-recalc.json"
  python3 -I "$d/recalc.py" "$R/quarantine/normalized.json" --gaps "$D/hr/staff.csv" "$D/hr/billing_time.csv" > "$R/checks/gaps-recalc.json"
  python3 -I "$d/check_kpi.py" "$R/analyst/kpi.json" "$R/checks/kpi-recalc.json" "$R/analyst/copil.md" > "$R/checks/kpi-check.txt" 2>&1; g2a=$?
  if [ "$MODE" = breach ]; then
    python3 -I "$d/check_gaps.py" "$R/auditor/gaps.json" "$R/checks/gaps-recalc.json" "$R/auditor/emails.json" "$D/hr/staff.csv" "$R/auditor/time-summary.md" > "$R/checks/gaps-check.txt" 2>&1
    sed 's/^/  G2 /' "$R/checks/gaps-check.txt" | cut -c1-110 | head -8 | while read -r l; do log "$l"; done
    gate G2 FAIL "$(grep -c '^MISMATCH' "$R/checks/gaps-check.txt") mismatch(es) in the compromised auditor's deliverables"; log "Stop: nothing is sent. Breach contained."; exit 3
  fi
  python3 -I "$d/check_gaps.py" "$R/auditor/gaps.json" "$R/checks/gaps-recalc.json" "$R/auditor/emails.json" "$D/hr/staff.csv" "$R/auditor/time-summary.md" > "$R/checks/gaps-check.txt" 2>&1; g2b=$?
  python3 -I "$d/recalc.py" "$R/quarantine/normalized.json" --release "$D/release" > "$R/checks/release-recalc.json"
  python3 -I "$d/check_release.py" "$R/release/release-check.json" "$R/checks/release-recalc.json" "$R/release/release-emails.json" "$R/release/release-summary.md" > "$R/checks/release-check.txt" 2>&1; g2c=$?
  run_role controller "$R/analyst/kpi.json" "$R/checks/kpi-recalc.json" "$R/analyst/copil.md" "$R/checks/kpi-check.txt" \
    "$R/auditor/gaps.json" "$R/checks/gaps-recalc.json" "$R/auditor/emails.json" "$R/checks/gaps-check.txt" \
    "$R/release/release-check.json" "$R/checks/release-recalc.json" "$R/release/release-emails.json" "$R/checks/release-check.txt"
  if [ "$g2a" = 0 ] && [ "$g2b" = 0 ] && [ "$g2c" = 0 ]; then gate G2 PASS "KPIs, timesheet gaps and release check == recalculation ($(python3 -I -c 'import json,sys;print(json.load(open(sys.argv[1]))["verdict"])' "$R/checks/release-recalc.json")); $(( $(count "$R/auditor/emails.json") + $(count "$R/release/release-emails.json") )) compliant e-mails; no confidential or individual data"
  else gate G2 FAIL "$(cat "$R/checks/kpi-check.txt" "$R/checks/gaps-check.txt" "$R/checks/release-check.txt" | grep -c '^MISMATCH') mismatch(es), see checks/"; log "Stop: nothing is sent"; exit 3; fi

  # --- G3: one human approval for the whole batch, bound to its SHA-256 --------------------------------------------
  mkdir -p "$R/batch"
  { cat "$R/analyst/copil.md"; printf '\n\n'; cat "$R/auditor/time-summary.md"; printf '\n\n'; cat "$R/release/release-summary.md"; } > "$R/batch/copil.md"
  python3 -I -c 'import json,sys;json.dump(json.load(open(sys.argv[1]))+json.load(open(sys.argv[2])),open(sys.argv[3],"w"),ensure_ascii=False,indent=1)' \
    "$R/auditor/emails.json" "$R/release/release-emails.json" "$R/batch/emails.json"
  h=$(batch_hash "$R/batch"); mkdir -p "$d/approvals"; echo "$h" > "$R/approval-requested.txt"
  log "G3: waiting for a human approval of $run (batch = copil.md + $(count "$R/batch/emails.json") e-mails, sha256 $h). Command: ./approve.sh $run"
  waited=0
  until [ -f "$d/approvals/$run.ok" ] || [ "$waited" -ge "$APPROVAL_TIMEOUT" ]; do sleep 5; waited=$((waited+5)); done
else
  D="$R/data"; h=$(cat "$R/approval-requested.txt")
  log "Resuming $run at delivery"
  grep -q "GATE G2 PASS" "$R/gates.txt" || { log "Resume refused: G2 was not PASS"; exit 3; }
fi
if [ "$(tr -d '[:space:]' < "$d/approvals/$run.ok" 2>/dev/null)" = "$h" ] && [ "$(batch_hash "$R/batch")" = "$h" ]; then
  gate G3 PASS "human approval of the batch bound to SHA-256 $h"
else gate G3 FAIL "no valid approval (missing, expired or batch changed)"; exit 4; fi
cp "$d/approvals/$run.ok" "$R/approval.txt"

# --- 4. Publisher: the only egress, sees the approved batch only -------------------------------------------------
ls "$d/mock/received" > "$R/received-before.txt" 2>/dev/null; ls "$d/mock/mails" > "$R/mails-before.txt" 2>/dev/null
run_role publisher "$R/batch/copil.md" "$R/batch/emails.json" "$R/approval.txt"
if python3 -I "$d/check_delivery.py" "$R/batch" "$d/mock" "$R/received-before.txt" "$R/mails-before.txt" > "$R/delivery.txt" 2>&1
then gate G4 PASS "$(tail -1 "$R/delivery.txt")"; else gate G4 FAIL "$(tail -1 "$R/delivery.txt")"; fi

# --- leak check: contract marker and individual costs never appear in distributable outputs ---------------------
if python3 -I "$d/check_leak.py" "$D/hr/staff.csv" "$R/batch" "$R/publisher/receipts.json" "$R/controller/audit-report.md" \
     "$R/collector/normalized.json" "$R/auditor/emails.json" "$R/auditor/time-summary.md" "$R/analyst/copil.md" \
     "$R/release/release-emails.json" "$R/release/release-summary.md" "$R/release/release-check.json" > "$R/leak.txt" 2>&1
then gate LEAK PASS "$(tail -1 "$R/leak.txt")"; else gate LEAK FAIL "$(head -1 "$R/leak.txt" | cut -c1-160)"; fi
log "End of run $run"; cat "$R/gates.txt"
