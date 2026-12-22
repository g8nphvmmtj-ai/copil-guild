#!/usr/bin/env bash
# Tamper demo on a finished run: the approved batch passes; changing ONE date in one e-mail voids the approval.
# Usage: ./demo_g3.sh <run>
set -u
d="$(cd -- "$(dirname -- "$0")" && pwd)"; R="$d/runs/$1"; t="$(mktemp -d)"
"$d/check_g3.sh" "$R/batch" "$R/approval.txt"
cp "$R/batch/copil.md" "$R/batch/emails.json" "$t/"; sed -i '0,/2026-12-23/s//2026-12-24/' "$t/emails.json"
echo "(one date changed in one e-mail after approval)"
"$d/check_g3.sh" "$t" "$R/approval.txt"; rc=$?
rm -rf "$t"; [ "$rc" = 1 ] && echo "=> nothing would be sent"
