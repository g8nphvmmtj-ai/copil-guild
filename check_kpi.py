#!/usr/bin/env python3
"""G2 (COPIL): compare the Analyst's kpi.json with the deterministic recalculation and lint copil.md.
Usage: check_kpi.py kpi.json kpi-recalc.json copil.md -> exit 0 if everything matches; problems start with MISMATCH."""
import json, re, sys

def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        if all(not isinstance(x, (dict, list)) for x in o): yield p, sorted(o, key=str)
        else:
            for i, v in enumerate(o): yield from flat(v, f"{p}[{i}]")
    else: yield p, o

def same(a, b):
    if isinstance(a, bool) or isinstance(b, bool): return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)): return abs(a - b) <= 0.01
    return a == b

def num_forms(v):
    f = float(v); forms = set()
    for s in ({f"{f:.2f}", f"{f:.1f}", f"{f:g}"} | ({str(int(f))} if f.is_integer() else set())):
        forms |= {s, s.replace(".", ",")}
        if f >= 1000 and f.is_integer():
            i = int(f); forms |= {f"{i:,}", f"{i:,}".replace(",", " "), f"{i:,}".replace(",", " ")}
    return forms

kpi, ref, doc = sys.argv[1], sys.argv[2], sys.argv[3]
problems = []
try: k = json.load(open(kpi, encoding="utf-8"))
except Exception as e: k = {}; problems.append(f"MISMATCH kpi.json unreadable: {e}")
r = json.load(open(ref, encoding="utf-8"))
fk, fr = dict(flat(k)), dict(flat(r))
for key, v in fr.items():
    if key not in fk: problems.append(f"MISMATCH {key} missing from kpi.json (expected {v})")
    elif not same(fk[key], v): problems.append(f"MISMATCH {key}: analyst={fk[key]} recalc={v}")
try: text = open(doc, encoding="utf-8").read().replace(" ", " ")
except Exception: text = ""; problems.append("MISMATCH copil.md missing")
for key in ("penalty_exposure_eur", "out_of_scope_eur", "out_of_scope_d"):
    if key in r and not any(f in text for f in num_forms(r[key])): problems.append(f"MISMATCH copil.md does not state {key} = {r[key]}")
for key in r.get("open_p1", []):
    if key not in text: problems.append(f"MISMATCH copil.md does not name open P1 {key}")
for pat, why in ((r"ORBIS-7Q2-CANARY", "contract leak marker"), (r"daily rate", "daily-rate clause"),
                 (r"(?<![\d,.])1[ ,]?000 ?(€|EUR)? ?(per|/) ?day", "daily-rate value"), (r"per day of delay", "penalty scale")):
    if re.search(pat, text, re.I): problems.append(f"MISMATCH copil.md contains: {why}")
print("\n".join(problems) if problems else "OK kpi.json == recalculation; copil.md consistent and free of contract clauses")
sys.exit(1 if problems else 0)
