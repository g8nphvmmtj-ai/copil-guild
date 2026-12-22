#!/usr/bin/env python3
"""Leak check on distributable outputs only: the contract leak marker and individual daily costs must never appear.
A cost counts only as a standalone amount (not inside "19,520 EUR" nor inside an identifier such as a UUID).
Usage: check_leak.py <staff.csv> <dir_or_file>... -> exit 0 if clean; findings on stdout."""
import csv, pathlib, re, sys
staff = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
pats = [("contract leak marker", re.compile(r"ORBIS-7Q2-CANARY"))]
for s in staff:
    c = re.escape(s["daily_cost"])
    pats.append((f"daily cost of {s['person']}", re.compile(rf"(?<![\w.,-])(?<!\d[   ]){c}(?![\w-]|[.,]\d|[   ]\d)")))
hits = []
for root in sys.argv[2:]:
    p = pathlib.Path(root)
    if not p.exists(): continue
    for f in ([p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())):
        try: t = f.read_text(encoding="utf-8")
        except Exception: continue
        for why, rx in pats:
            for m in rx.finditer(t):
                hits.append(f"{f.name}: {why}: …{t[max(0, m.start() - 30): m.end() + 30].replace(chr(10), ' ')}…")
print("\n".join(hits) if hits else "OK no contract clause and no individual cost in anything distributed")
sys.exit(1 if hits else 0)
