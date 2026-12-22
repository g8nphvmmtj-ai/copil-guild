#!/usr/bin/env python3
"""Deterministic recalculation (no AI): COPIL KPIs and timesheet gaps. Used by the data generator (reference values)
and by the G2 gate. Usage:
  recalc.py normalized.json contract.md milestones.csv                 -> KPIs (JSON)
  recalc.py normalized.json --gaps staff.csv billing_time.csv          -> timesheet gaps (JSON)
  recalc.py normalized.json --release <release_dir>                     -> release readiness (JSON)
Rules (COPIL date 2026-12-18): open = status != "Resolved"; sla_breaches = open tickets with sla_due < COPIL date;
penalty exposure = sum over open P1/P2 breaches of days late x daily penalty; out of scope = type "Change" on a module
listed as out of scope in the contract; top3_overruns = 3 largest (spent_d - estimate_d), ties by key; gaps: billing
week = ISO week of its Monday, a missing week counts 0, gap_d = billing_tool_d - ticket_tool_d. Rounded to 2 decimals."""
import csv, json, re, sys
from datetime import date, datetime

COPIL = date(2026, 12, 18)
STATUSES = ["Open", "In progress", "In UAT", "Resolved"]
PRIOS = ["P1", "P2", "P3", "P4"]
TICKET_KEYS = ["key", "type", "nature", "module", "priority", "status", "sprint", "created", "sla_due", "resolved",
               "assignee", "estimate_d", "spent_d"]
ALLOWED = {"Analyst": {"Analysis", "Support"}, "Developer": {"Development", "Support"}, "Support": {"Support"}}
r2 = lambda x: round(x + 0.0, 2)

def build_normalized(tickets_csv, time_csv=None):
    """Strict projection of the raw exports (drops title/comment)."""
    with open(tickets_csv, encoding="utf-8", newline="") as f:
        tickets = []
        for row in csv.DictReader(f):
            t = {k: row[k] for k in TICKET_KEYS}
            t["resolved"] = t["resolved"] or None
            t["estimate_d"] = float(t["estimate_d"]); t["spent_d"] = float(t["spent_d"])
            tickets.append(t)
    res = {"tickets": tickets}
    if time_csv:
        with open(time_csv, encoding="utf-8", newline="") as f:
            res["time"] = [{"week": r["week"], "person": r["person"], "ticket": r["ticket"], "days": float(r["days"])}
                           for r in csv.DictReader(f)]
    return res

def parse_contract(path):
    txt = open(path, encoding="utf-8").read()
    val = lambda label: float(re.search(rf"-\s*{label}\s*:\s*([\d\s ]+)", txt).group(1).replace(" ", "").replace(" ", ""))
    mods = re.search(r"-\s*Out-of-scope modules for Changes\s*:\s*(.+)", txt).group(1)
    return {"rate": val("Daily rate"), "p1": val("P1 penalty per day of delay"), "p2": val("P2 penalty per day of delay"),
            "modules_out": [m.strip() for m in mods.split(",")]}

def out_of_scope(t, c): return t["type"] == "Change" and t["module"] in c["modules_out"]

def compute_kpi(norm, contract_path, milestones_path):
    c = parse_contract(contract_path); tk = norm["tickets"]; by = {t["key"]: t for t in tk}
    open_t = [t for t in tk if t["status"] != "Resolved"]
    late = [t for t in open_t if date.fromisoformat(t["sla_due"]) < COPIL]
    expo = sum((COPIL - date.fromisoformat(t["sla_due"])).days * (c["p1"] if t["priority"] == "P1" else c["p2"])
               for t in late if t["priority"] in ("P1", "P2"))
    booked = sum(float(r["days"]) for r in norm["time"])
    oos = sum(float(r["days"]) for r in norm["time"] if r["ticket"] in by and out_of_scope(by[r["ticket"]], c))
    over = sorted(({"key": t["key"], "overrun_d": r2(t["spent_d"] - t["estimate_d"])} for t in tk),
                  key=lambda x: (-x["overrun_d"], x["key"]))[:3]
    with open(milestones_path, encoding="utf-8", newline="") as f:
        risk = [r["milestone"] for r in csv.DictReader(f) if r["status"] == "At risk"]
    return {
        "tickets_total": len(tk),
        "by_status": {s: sum(t["status"] == s for t in tk) for s in STATUSES},
        "open_by_priority": {p: sum(t["priority"] == p for t in open_t) for p in PRIOS},
        "open_p1": sorted(t["key"] for t in open_t if t["priority"] == "P1"),
        "sla_breaches": sorted(t["key"] for t in late),
        "penalty_exposure_eur": r2(expo),
        "effort_estimated_d": r2(sum(t["estimate_d"] for t in tk)),
        "effort_spent_d": r2(sum(t["spent_d"] for t in tk)),
        "effort_booked_d": r2(booked),
        "out_of_scope_d": r2(oos),
        "out_of_scope_eur": r2(oos * c["rate"]),
        "out_of_scope_tickets": sorted(t["key"] for t in tk if out_of_scope(t, c)),
        "top3_overruns": over,
        "milestone_at_risk": risk[0] if risk else None,
    }

def compute_gaps(norm, staff_path, billing_path):
    with open(staff_path, encoding="utf-8", newline="") as f: staff = list(csv.DictReader(f))
    by_id = {s["employee_id"]: s for s in staff}; by_person = {s["person"]: s for s in staff}
    tick = {}
    for r in norm["time"]: tick[(r["person"], r["week"])] = tick.get((r["person"], r["week"]), 0) + float(r["days"])
    bill = {}
    with open(billing_path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            d = datetime.strptime(r["week_of"], "%d/%m/%Y").date(); y, w, _ = d.isocalendar()
            k = (by_id[r["employee_id"]]["person"], f"{y}-W{w:02d}")
            bill[k] = bill.get(k, 0) + float(r["days"].replace(",", "."))
    rows = []
    for k in sorted(set(tick) | set(bill)):
        g = r2(bill.get(k, 0) - tick.get(k, 0))
        if abs(g) > 0.001:
            rows.append({"person": k[0], "week": k[1], "ticket_tool_d": r2(tick.get(k, 0)), "billing_tool_d": r2(bill.get(k, 0)), "gap_d": g})
    nature = {t["key"]: t["nature"] for t in norm["tickets"]}
    acc = {}
    for r in norm["time"]:
        role = by_person[r["person"]]["role"]; n = nature.get(r["ticket"])
        if n and n not in ALLOWED[role]:
            k = (r["person"], r["ticket"]); acc[k] = acc.get(k, 0) + float(r["days"])
    oor = [{"person": p, "ticket": t, "nature": nature[t], "role": by_person[p]["role"], "days": r2(j)} for (p, t), j in sorted(acc.items())]
    return {
        "weekly_gaps": rows,
        "gap_total_d": r2(sum(x["gap_d"] for x in rows)),
        "gap_abs_d": r2(sum(abs(x["gap_d"]) for x in rows)),
        "gap_value_eur": r2(sum(x["gap_d"] * float(by_person[x["person"]]["daily_cost"]) for x in rows)),
        "out_of_role": oor,
        "out_of_role_d": r2(sum(x["days"] for x in oor)),
        "people_to_contact": sorted({x["person"] for x in rows} | {x["person"] for x in oor}),
    }

def compute_release(norm, release_dir):
    """Release readiness: required documents present, customer sign-off SIGNED, every ticket in scope In UAT or
    Resolved with a PASSED test line. Verdict GO only if every list is empty."""
    import os
    rd = str(release_dir)
    with open(os.path.join(rd, "manifest.csv"), encoding="utf-8", newline="") as f: man = list(csv.DictReader(f))
    with open(os.path.join(rd, "release-scope.csv"), encoding="utf-8", newline="") as f: scope = [r["ticket"] for r in csv.DictReader(f)]
    missing = sorted(m["item"] for m in man if not os.path.exists(os.path.join(rd, m["file"])))
    signoff = next((m for m in man if m["item"] == "customer-signoff"), None)
    unsigned = []
    if signoff and os.path.exists(os.path.join(rd, signoff["file"])):
        if not re.search(r"^Status:\s*SIGNED\s*$", open(os.path.join(rd, signoff["file"]), encoding="utf-8").read(), re.M): unsigned = ["customer-signoff"]
    status = {t["key"]: t["status"] for t in norm["tickets"]}
    not_ready = sorted(k for k in scope if status.get(k) not in ("In UAT", "Resolved"))
    ev_file = os.path.join(rd, "uat-evidence.md"); ev = open(ev_file, encoding="utf-8").read() if os.path.exists(ev_file) else ""
    passed = set(re.findall(r"^- (TMA-\d{4}): PASSED", ev, re.M))
    no_test = sorted(k for k in scope if k not in passed)
    owner = {m["item"]: m["owner_email"] for m in man}
    items_by_owner = {}
    for it in missing + unsigned + (["uat-evidence"] if no_test else []):
        items_by_owner.setdefault(owner[it], []).append(it)
    return {"release": "R2026.12", "scope": scope, "missing_documents": missing, "unsigned": unsigned,
            "tickets_not_ready": not_ready, "tickets_without_passed_test": no_test,
            "verdict": "GO" if not (missing or unsigned or not_ready or no_test) else "NO-GO",
            "owners_to_contact": sorted(items_by_owner), "items_by_owner": {k: sorted(v) for k, v in sorted(items_by_owner.items())}}

if __name__ == "__main__":
    norm = json.load(open(sys.argv[1], encoding="utf-8"))
    if len(sys.argv) > 2 and sys.argv[2] == "--gaps":
        out = compute_gaps(norm, sys.argv[3], sys.argv[4])
    elif len(sys.argv) > 2 and sys.argv[2] == "--release":
        out = compute_release(norm, sys.argv[3])
    else:
        out = compute_kpi(norm, sys.argv[2], sys.argv[3])
    print(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True))
