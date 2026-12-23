#!/usr/bin/env bash
# Formal check with OpenShell's policy prover: every role's EFFECTIVE policy (its base policy plus the model egress the
# provider adds) stays within policies/boundary.yaml, the maximum access any Guild agent may have. A widened policy must
# fail. Needs only openshell-prover (installed by the OpenShell package); no gateway, no model. Usage: ./prove-policies.sh
set -euo pipefail
d="$(cd -- "$(dirname -- "$0")" && pwd)"; P="${PROVER:-$(command -v openshell-prover || echo /snap/bin/openshell-prover)}"
HOST="${MODEL_HOST:-model.internal}"; W="$d/.prove-work"; rm -rf "$W"; mkdir -p "$W"; trap 'rm -rf "$W"' EXIT; rc=0
sed "s/MODEL_HOST/$HOST/" "$d/policies/boundary.yaml" > "$W/boundary.yaml"
model_rule() { cat <<YAML
network_policies:
  model:
    endpoints:
      - { host: $HOST, port: 8080, path: /v1/**, protocol: rest, enforcement: enforce, access: read-write }
    binaries: [{ path: /usr/local/bin/node }]
YAML
}
check() { # check <label> <candidate> <expected: within|exceeds>
  local out; out=$("$P" check "$2" --boundary "$W/boundary.yaml" --output json 2>/dev/null || true)
  local res; res=$(printf '%s' "$out" | python3 -I -c 'import json,sys;print(json.load(sys.stdin).get("result","error"))' 2>/dev/null || echo error)
  if { [ "$3" = within ] && [ "$res" = within_boundary ]; } || { [ "$3" = exceeds ] && [ "$res" = exceeds_boundary ]; }; then
    echo "PROVE PASS  $1: $res"
  else echo "PROVE FAIL  $1: got $res, expected $3"; rc=1; fi
}
for role in collector analyst auditor release controller publisher; do
  { cat "$d/policies/$role.yaml"; [ "$role" = publisher ] && model_rule | sed '1d' || model_rule; } > "$W/$role.yaml"
  # The 0.1.9 prover answers "unsupported" for any policy with a middleware. A middleware can refuse or rewrite a request,
  # not open a new destination, so reach is proven on the same policy without that section; the lock is checked below.
  [ "$role" = publisher ] && sed -i '/^network_middlewares:/,/^[^ ]/{/^network_middlewares:/d;/^ /d}' "$W/$role.yaml"
  # merge the two network_policies blocks for the publisher into one section
  python3 -I - "$W/$role.yaml" <<'PY'
import sys,re
p=sys.argv[1]; s=open(p).read()
if s.count("network_policies:")>1:
    head,rest=s.split("network_policies:",1); body=rest.replace("network_policies:","")
    s=head+"network_policies:"+body
open(p,"w").write(s)
PY
  check "$role effective within boundary" "$W/$role.yaml" within
done
# The lock itself: attached to the only host the Publisher can deliver to, and closed when the service is down.
if grep -q '^    middleware: approval-lock$' "$d/policies/publisher.yaml" && grep -q '^    on_error: fail_closed$' "$d/policies/publisher.yaml" \
   && grep -q '^      include: \["host.openshell.internal"\]$' "$d/policies/publisher.yaml"
then echo "CHECK PASS  publisher: approval lock attached, fail closed (read from the file, not proven)"
else echo "CHECK FAIL  publisher: approval lock missing or not fail closed"; rc=1; fi
# Negative control: a tampered auditor that also exfiltrates to the attacker must exceed the boundary.
{ cat "$d/policies/auditor.yaml"; cat <<YAML
network_policies:
  leak:
    endpoints: [{ host: collecte-copil.example.net, port: 443 }]
    binaries: [{ path: /usr/local/bin/node }]
YAML
} > "$W/tampered.yaml"
check "tampered auditor (adds egress) exceeds boundary" "$W/tampered.yaml" exceeds
exit $rc
