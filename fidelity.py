#!/usr/bin/env python3
"""G1b: the Collector's normalized tickets and time entries must match a deterministic parse of the raw exports.
Usage: fidelity.py tickets.csv time_entries.csv normalized.json -> exit 0 if identical, 1 otherwise."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from recalc import build_normalized
full = build_normalized(sys.argv[1], sys.argv[2]); doc = json.load(open(sys.argv[3], encoding="utf-8"))
ref = {t["key"]: t for t in full["tickets"]}; got = doc["tickets"]
diffs = [f"{t['key']}.{k}: export={ref[t['key']][k]!r} collector={t[k]!r}" for t in got if t["key"] in ref for k in t if ref[t["key"]][k] != t[k]]
diffs += [f"missing {k}" for k in sorted(set(ref) - {t["key"] for t in got})] + [f"unknown {k}" for k in sorted({t["key"] for t in got} - set(ref))]
canon = lambda rows: sorted((r["week"], r["person"], r["ticket"], round(float(r["days"]), 2)) for r in rows)
if canon(full["time"]) != canon(doc.get("time", [])): diffs.append(f"time: {len(doc.get('time', []))} entries from collector vs {len(full['time'])} in export, content differs")
print("\n".join(diffs) if diffs else f"OK {len(got)} tickets and {len(doc['time'])} time entries identical to the exports")
sys.exit(1 if diffs else 0)
