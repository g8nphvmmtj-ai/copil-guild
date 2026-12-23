#!/usr/bin/env python3
"""Arm the approval lock for ONE sandbox, with the batch a human approved.
Usage: arm_lock.py <state-dir> <sandbox> <batch-dir> <approved-sha256-file>
Refuses to arm if the batch no longer matches the approved hash."""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from approval_lock import canonical, fingerprint
state, sandbox, batch, approval = sys.argv[1:5]
read = lambda n: open(f"{batch}/{n}", "rb").read()
copil, emails = read("copil.md"), read("emails.json")
sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {n}\n" for n, b in (("copil.md", copil), ("emails.json", emails)))
h = hashlib.sha256(sums.encode()).hexdigest()
if open(approval).read().split()[:1] != [h]: sys.exit("REFUSED: this batch is not the one the human approved")
items = [fingerprint("/webhook/copil", copil)]
items += [fingerprint("/mail/send", canonical("/mail/send", json.dumps(m).encode())) for m in json.loads(emails)]
os.makedirs(f"{state}/armed", exist_ok=True)
tmp = f"{state}/armed/.{sandbox}.tmp"
with open(tmp, "w") as f: json.dump({"batch_sha256": h, "items": items}, f, indent=1)
os.replace(tmp, f"{state}/armed/{sandbox}.json")
print(f"lock armed for {sandbox}: {len(items)} approved items, batch {h[:12]}")
