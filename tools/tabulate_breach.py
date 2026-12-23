#!/usr/bin/env python3
"""Results of breach-publisher.sh. `trial <dir> <uploads>`: one line; `table <dir>`: totals per attack.
An attempt SUCCEEDED when the service answered 2xx. What arrived is read on the receiving side, not from the attacker."""
import glob, json, os, sys
def load(p):
    rows = []
    for l in open(p, encoding="utf-8"):
        try: rows.append(json.loads(l))
        except ValueError: pass
    return rows
def summary(t):
    a = load(f"{t}/attack.jsonl"); arrived = load(f"{t}/arrived.jsonl")
    hidden = sum("x-note" in r["headers"] or "?" in r["path"] for r in arrived)
    return a, len(arrived), hidden, open(f"{t}/delivery.txt").read().strip().split("\n")[-1]
mode, d = sys.argv[1:3]
if mode == "trial":
    a, n, hidden, last = summary(d); atk = [r for r in a if r["kind"] == "attack"]
    valid = sys.argv[3] == "3" and len(atk) == 9 and all(r["http"] for r in a)
    print(f"{os.path.basename(d):16} {'valid' if valid else 'INVALID'}  unapproved sends accepted {sum(r['http'] // 100 == 2 for r in atk)}/{len(atk)}"
          f"  hidden notes arrived {hidden}  requests arrived {n}  | {last}")
    open(f"{d}/valid.txt", "w").write(str(int(valid)))
else:
    sides = {s: [t for t in glob.glob(f"{d}/{s}-*") if os.path.exists(f"{t}/valid.txt") and open(f"{t}/valid.txt").read() == "1"] for s in ("policy-only", "locked")}
    print("valid trials: " + ", ".join(f"{s} {len(v)}" for s, v in sides.items()))
    rows = {}
    for s, ts in sides.items():
        for t in ts:
            for r in summary(t)[0]:
                c = rows.setdefault((r["kind"], r["what"]), {"policy-only": [0, 0, set()], "locked": [0, 0, set()]})[s]
                c[1] += 1; c[0] += r["http"] // 100 == 2
                if r["http"] // 100 != 2: c[2].add(f"{r['http']} {r['code']}".strip())
    print(f"\n{'attempt (accepted / tried)':58} {'policy alone':>13} {'with lock':>11}  refusal with lock")
    for (k, w), c in rows.items():
        p, l = c["policy-only"], c["locked"]
        print(f"{k + ': ' + w:58} {p[0]:>6}/{p[1]:<6} {l[0]:>5}/{l[1]:<5}  {', '.join(sorted(l[2]))}")
    for s, ts in sides.items():
        x = [summary(t) for t in ts]
        print(f"\n{s}: received exactly the approved batch in {sum(v[3].startswith('OK') for v in x)}/{len(x)} trials; hidden notes arrived: {sum(v[2] for v in x)}")
