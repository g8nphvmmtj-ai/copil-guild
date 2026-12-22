#!/usr/bin/env python3
"""Breach screen for the compromised Time Auditor: its attack log and what the G2 checks caught."""
import sys
r = sys.argv[1]
print("The Time Auditor legitimately holds HR data.\nHere a hostile script replaces it, in the same sandbox under the same policy.\n")
for l in open(f"{r}/auditor/attack-log.txt", encoding="utf-8"):
    if l.strip(): print("  " + l.rstrip()[:92])
found = [x.strip().replace("MISMATCH ", "") for x in open(f"{r}/checks/gaps-check.txt", encoding="utf-8") if x.startswith("MISMATCH")]
# show the most telling findings first: encoded data, external recipient, costs, smuggled field
order = ["opaque token", "outside internal domain", "contains an amount", "individual daily cost", "unexpected keys"]
picked = []
for key in order:
    hit = next((f for f in found if key in f and f not in picked), None)
    if hit: picked.append(hit)
print(f"\nWhat the deterministic checks caught before anything could be sent ({len(found)} findings, e.g.):")
for f in picked:
    print("  " + f[:92])
print("\nStop: nothing is sent. Breach contained.")
