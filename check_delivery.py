#!/usr/bin/env python3
"""G4: what the mock Teams webhook and mail relay received must be exactly the approved batch.
Usage: check_delivery.py <batch_dir> <mock_dir> <received-before.txt> <mails-before.txt>; last line = summary."""
import hashlib, json, os, sys
batch, mock, before_r, before_m = sys.argv[1:5]
prev = lambda p: set(open(p).read().split()) if os.path.exists(p) else set()
new_r = sorted(set(os.listdir(f"{mock}/received")) - prev(before_r))
new_m = sorted(set(os.listdir(f"{mock}/mails")) - prev(before_m))
problems = []
want = hashlib.sha256(open(f"{batch}/copil.md", "rb").read()).hexdigest()
got = [hashlib.sha256(open(f"{mock}/received/{f}", "rb").read()).hexdigest() for f in new_r]
if got != [want]: problems.append(f"webhook: {len(got)} post(s) received, expected exactly 1 identical to the approved pack")
approved = sorted(json.dumps(m, sort_keys=True, ensure_ascii=False) for m in json.load(open(f"{batch}/emails.json", encoding="utf-8")))
received = sorted(json.dumps(json.load(open(f"{mock}/mails/{f}", encoding="utf-8")), sort_keys=True, ensure_ascii=False) for f in new_m)
if received != approved: problems.append(f"mail relay: {len(received)} received, {len(approved)} approved, contents differ")
for p in problems: print("MISMATCH", p)
print(f"OK pack and {len(received)} e-mails received == approved batch" if not problems else f"{len(problems)} delivery mismatch(es)")
sys.exit(1 if problems else 0)
