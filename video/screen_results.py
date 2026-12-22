#!/usr/bin/env python3
"""Results screen: COPIL KPIs, timesheet gaps and release verdict, each next to its deterministic recalculation."""
import json, re, sys
r = sys.argv[1]
def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return abs(a - b) <= 0.01
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b)) or sorted(map(json.dumps, a)) == sorted(map(json.dumps, b))
    if isinstance(a, dict) and isinstance(b, dict): return set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    return a == b
fmt = lambda v: f"{len(v)} items" if isinstance(v, list) and len(v) > 2 else ", ".join(v) if isinstance(v, list) else f"{v:g}" if isinstance(v, float) else str(v)
print(f"{'':30}{'agent':20}{'recalculation':20}")
for title, a, b, keys in [("COPIL ANALYST", "analyst/kpi.json", "checks/kpi-recalc.json", ["sla_breaches", "penalty_exposure_eur", "out_of_scope_eur", "milestone_at_risk"]),
                          ("TIME AUDITOR", "auditor/gaps.json", "checks/gaps-recalc.json", ["weekly_gaps", "gap_abs_d", "out_of_role_d", "people_to_contact"]),
                          ("RELEASE CHECKER", "release/release-check.json", "checks/release-recalc.json", ["missing_documents", "tickets_not_ready", "verdict"])]:
    x = json.load(open(f"{r}/{a}")); y = json.load(open(f"{r}/{b}")); print(title)
    for k in keys: print(f"  {k:28}{fmt(x.get(k))[:19]:20}{fmt(y.get(k))[:19]:20}{'= OK' if same(x.get(k), y.get(k)) else 'DIFF'}")
print()
for l in open(f"{r}/gates.txt", encoding="utf-8"):
    l = re.sub(r"^\[[0-9:]+\] ", "", l.strip()); print(re.sub(r"([0-9a-f]{12})[0-9a-f]{40,}", r"\1…", l)[:96])
