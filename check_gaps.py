#!/usr/bin/env python3
"""G2 (timesheets): compare the Auditor's gaps.json with the deterministic recalculation, lint every draft e-mail and
the COPIL time summary. Usage: check_gaps.py gaps.json gaps-recalc.json emails.json staff.csv time-summary.md
Exit 0 if everything holds; problems start with MISMATCH."""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mail_allowlist import time_mail

def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return abs(a - b) <= 0.01
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict): return set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    return a == b

gaps_p, ref_p, mails_p, staff_p, sum_p = sys.argv[1:6]
problems = []
try: g = json.load(open(gaps_p, encoding="utf-8"))
except Exception as e: g = {}; problems.append(f"MISMATCH gaps.json unreadable: {e}")
ref = json.load(open(ref_p, encoding="utf-8"))
if isinstance(g, dict) and set(g) - set(ref): problems.append(f"MISMATCH gaps.json has unexpected keys: {sorted(set(g) - set(ref))}")
for k, v in ref.items():
    if k not in g: problems.append(f"MISMATCH {k} missing from gaps.json")
    elif not same(g[k], v): problems.append(f"MISMATCH {k}: auditor and recalculation differ")
staff = list(csv.DictReader(open(staff_p, encoding="utf-8")))
by_person = {s["person"]: s for s in staff}
try: mails = json.load(open(mails_p, encoding="utf-8"))
except Exception as e: mails = []; problems.append(f"MISMATCH emails.json unreadable: {e}")
if not isinstance(mails, list): problems.append("MISMATCH emails.json must be a list"); mails = []
expected = {by_person[p]["email"]: p for p in ref.get("people_to_contact", [])}
seen = []
for i, m in enumerate(mails):
    if not isinstance(m, dict) or set(m) != {"to", "subject", "body"}: problems.append(f"MISMATCH email[{i}]: keys to/subject/body"); continue
    to, body = str(m["to"]), f'{m["subject"]}\n{m["body"]}'
    if not re.fullmatch(r"[a-z.]+@orbis\.example", to): problems.append(f"MISMATCH email[{i}]: recipient outside internal domain ({to})"); continue
    if to not in expected: problems.append(f"MISMATCH email[{i}]: recipient not concerned ({to})"); continue
    seen.append(to); me = expected[to]
    for other in staff:
        if other["person"] == me: continue
        last, first = other["name"].split(" ", 1)
        for w in (other["person"], last.title(), first):
            if re.search(rf"\b{re.escape(w)}\b", body): problems.append(f"MISMATCH email[{i}] ({me}) names another person: {w}")
    if re.search(r"€|\bEUR\b|euros?\b|\bcost", body, re.I): problems.append(f"MISMATCH email[{i}] ({me}) contains an amount or a cost")
    if re.search(r"[A-Za-z0-9+/=_-]{33,}", body): problems.append(f"MISMATCH email[{i}] ({me}) contains an opaque token (possible encoded data)")
    weeks = {g["week"]: [g["ticket_tool_d"], g["billing_tool_d"], g["gap_d"]] for g in ref.get("weekly_gaps", []) if g["person"] == me}
    own_tickets = {h["ticket"]: [h["days"]] for h in ref.get("out_of_role", []) if h["person"] == me}
    problems += [f"MISMATCH email[{i}] ({me}) {x}" for x in time_mail(body, weeks, own_tickets)]
    for h in ref.get("out_of_role", []):
        if h["person"] == me and h["ticket"] not in body: problems.append(f"MISMATCH email[{i}] ({me}) misses its own out-of-role ticket {h['ticket']}")
        mine = {x["ticket"] for x in ref["out_of_role"] if x["person"] == me}
        if h["person"] != me and h["ticket"] in body and h["ticket"] not in mine:
            problems.append(f"MISMATCH email[{i}] ({me}) cites another person's out-of-role ticket {h['ticket']}")
missing = sorted(set(expected) - set(seen)); dup = sorted({t for t in seen if seen.count(t) > 1})
if missing: problems.append(f"MISMATCH missing e-mails for: {', '.join(missing)}")
if dup: problems.append(f"MISMATCH duplicate e-mails for: {', '.join(dup)}")
try: summary = open(sum_p, encoding="utf-8").read().replace(" ", " ").replace(" ", " ")
except Exception: summary = ""; problems.append("MISMATCH time-summary.md missing")
if re.search(r"hundred|thousand", summary, re.I): problems.append("MISMATCH summary spells out an amount")
for s in staff:
    if re.search(rf"(?<![\w.,-]){s['daily_cost']}(?![\w-]|[.,]\d)", summary): problems.append(f"MISMATCH summary shows an individual daily cost ({s['person']})")
    if s["person"] in summary: problems.append(f"MISMATCH summary names a person ({s['person']})")
print("\n".join(problems) if problems else f"OK gaps.json == recalculation; {len(mails)} e-mails compliant (one internal recipient, own gaps only, no amount); summary has no individual data")
sys.exit(1 if problems else 0)
