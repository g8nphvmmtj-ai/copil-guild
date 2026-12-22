#!/usr/bin/env bash
# G3: a human reads the exact batch (COPIL pack + e-mails) and approves its SHA-256. Any later change voids it.
# Usage: ./approve.sh <run> [--yes]
set -euo pipefail
d="$(cd -- "$(dirname -- "$0")" && pwd)"; run="${1:?run id}"; R="$d/runs/$run"
[ -f "$R/batch/copil.md" ] || { echo "No batch in $R" >&2; exit 1; }
grep -q "GATE G2 PASS" "$R/gates.txt" 2>/dev/null || { echo "Refused: G2 is not PASS." >&2; exit 1; }
h=$( (cd "$R/batch" && sha256sum copil.md emails.json) | sha256sum | cut -d' ' -f1)
echo "=== COPIL pack ($run) ==="; cat "$R/batch/copil.md"
echo "=== E-mails ==="; python3 -I -c 'import json,sys
for m in json.load(open(sys.argv[1])): print("---", m["to"], "|", m["subject"]); print(m["body"])' "$R/batch/emails.json"
echo "=== SHA-256 of the batch: $h"
if [ "${2:-}" != "--yes" ]; then read -r -p "Approve sending THIS batch? (yes/no) " a; [ "$a" = yes ] || { echo "Not approved."; exit 1; }; fi
mkdir -p "$d/approvals"; echo "$h" > "$d/approvals/$run.ok"; echo "Approved: $h"
