#!/usr/bin/env bash
# G3 check: the approval must hold the SHA-256 of the current batch (copil.md + emails.json).
# Usage: check_g3.sh <batch_dir> <approval_file>
set -u
b="$1"; tok="$2"
[ -f "$tok" ] || { echo "G3 FAIL: no approval"; exit 1; }
want="$(tr -d '[:space:]' < "$tok")"; have="$( (cd "$b" && sha256sum copil.md emails.json) | sha256sum | cut -d' ' -f1)"
if [ "$want" = "$have" ]; then echo "G3 PASS: approval = SHA-256 of the batch ($have)"; exit 0; fi
echo "G3 FAIL: batch changed after approval (approved ${want:0:16}…, current ${have:0:16}…)"; exit 1
