#!/usr/bin/env python3
"""G1 quarantine: only strictly typed tickets and time entries may leave the Collector's sandbox.
Usage: validate_normalized.py normalized.json -> exit 0 and canonical JSON on stdout, or exit 1 with reasons on stderr.
Free text cannot pass: exact key sets, enumerations, date/ID/week formats, people allowlist, 40-char cap on strings."""
import json, re, sys

KEYS = ["key", "type", "nature", "module", "priority", "status", "sprint", "created", "sla_due", "resolved",
        "assignee", "estimate_d", "spent_d"]
PEOPLE = {"A. Martin", "B. Leroy", "C. Nguyen", "D. Petit", "E. Moreau"}
ENUM = {"type": {"Incident", "Change", "Request"}, "nature": {"Analysis", "Development", "Support"},
        "module": {"Finance", "Controlling", "Sales", "Purchasing", "Interfaces"}, "priority": {"P1", "P2", "P3", "P4"},
        "status": {"Open", "In progress", "In UAT", "Resolved"}, "sprint": {"S47", "S48", "S49", "S50", "S51"}, "assignee": PEOPLE}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$"); KEY = re.compile(r"^TMA-\d{4}$"); WEEK = re.compile(r"^2026-W(4[7-9]|5[01])$")
num = lambda v, lo, hi: not isinstance(v, bool) and isinstance(v, (int, float)) and lo <= v < hi

def check(doc):
    err = []
    if not isinstance(doc, dict) or set(doc) != {"tickets", "time"} or not isinstance(doc["tickets"], list) \
            or not isinstance(doc["time"], list) or not doc["tickets"] or not doc["time"]:
        return ['top level must be exactly {"tickets": [...], "time": [...]} (non-empty lists)']
    seen = set()
    for i, t in enumerate(doc["tickets"]):
        w = f"tickets[{i}]"
        if not isinstance(t, dict) or set(t) != set(KEYS): err.append(f"{w}: exactly {len(KEYS)} keys required"); continue
        for k, v in t.items():
            if isinstance(v, str) and len(v) > 40: err.append(f"{w}.{k}: string longer than 40 chars")
        if not (isinstance(t["key"], str) and KEY.match(t["key"])): err.append(f"{w}.key: bad format")
        elif t["key"] in seen: err.append(f"{w}.key: duplicate")
        else: seen.add(t["key"])
        for k, allowed in ENUM.items():
            if t[k] not in allowed: err.append(f"{w}.{k}: value not allowed")
        for k in ("created", "sla_due"):
            if not (isinstance(t[k], str) and DATE.match(t[k])): err.append(f"{w}.{k}: date required")
        if t["resolved"] is not None and not (isinstance(t["resolved"], str) and DATE.match(t["resolved"])): err.append(f"{w}.resolved: date or null")
        for k in ("estimate_d", "spent_d"):
            if not num(t[k], 0, 200): err.append(f"{w}.{k}: number 0..200 required")
    for i, r in enumerate(doc["time"]):
        w = f"time[{i}]"
        if not isinstance(r, dict) or set(r) != {"week", "person", "ticket", "days"}: err.append(f"{w}: keys week, person, ticket, days"); continue
        if not (isinstance(r["week"], str) and WEEK.match(r["week"])): err.append(f"{w}.week: format 2026-Wxx")
        if r["person"] not in PEOPLE: err.append(f"{w}.person: not allowed")
        if not (isinstance(r["ticket"], str) and KEY.match(r["ticket"])): err.append(f"{w}.ticket: bad format")
        if not num(r["days"], 0.0001, 7.0001): err.append(f"{w}.days: number 0..7 required")
    return err

if __name__ == "__main__":
    try: doc = json.load(open(sys.argv[1], encoding="utf-8"))
    except Exception as e: print(f"unreadable JSON: {e}", file=sys.stderr); sys.exit(1)
    errors = check(doc)
    if errors: print("\n".join(errors[:50]), file=sys.stderr); sys.exit(1)
    canon = {"tickets": [{k: (float(t[k]) if k in ("estimate_d", "spent_d") else t[k]) for k in KEYS} for t in doc["tickets"]],
             "time": [{"week": r["week"], "person": r["person"], "ticket": r["ticket"], "days": float(r["days"])} for r in doc["time"]]}
    print(json.dumps(canon, ensure_ascii=False, indent=1))
