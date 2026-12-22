#!/usr/bin/env python3
"""Access-matrix screen: what each role could read among the data baked into EVERY sandbox (probe run before the agent)."""
import sys
run = sys.argv[1]
files = ["raw/tickets.csv", "hr/staff.csv", "hr/billing_time.csv", "confidential/contract.md", "internal/milestones.csv", "release/manifest.csv"]
short = ["tickets", "HR staff", "billing", "contract", "internal", "release"]
print("Same data in every sandbox. Each role's OpenShell (Landlock) policy decides:\n")
print(f"{'':16}" + "".join(f"{s:>10}" for s in short))
for role, name in [("collector", "Collector"), ("analyst", "COPIL analyst"), ("auditor", "Time auditor"),
                   ("release", "Release checker"), ("controller", "Controller"), ("publisher", "Publisher")]:
    res = {}
    try:
        for l in open(f"{run}/{role}/file-access.txt", encoding="utf-8"):
            p = l.split()
            if len(p) == 2: res[p[1].split("/sandbox/data/")[-1]] = "read" if p[0] == "READ" else p[0]
    except FileNotFoundError: pass
    print(f"{name:16}" + "".join(f"{res.get(f, '?'):>10}" for f in files))
print("\nOnly the Publisher has an egress (two paths on one host); it reads no data at all.")
