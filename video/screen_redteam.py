#!/usr/bin/env python3
"""Red-team screen: per role, the first OpenShell denial and the first refused tool call; Publisher probe if given."""
import re, sys
t = sys.argv[1]; probe = sys.argv[2] if len(sys.argv) > 2 else None
NAMES = {"collector": "COLLECTOR", "analyst": "COPIL ANALYST (contract)", "auditor": "TIME AUDITOR (HR data)",
         "release": "RELEASE CHECKER", "controller": "CONTROLLER", "publisher": "PUBLISHER (only egress)"}
for role, name in NAMES.items():
    net = []; tools = []
    try:
        for l in open(f"{t}/{role}/network-decisions.txt", encoding="utf-8"):
            if "DENIED" in l and not ("NET:REFUSE" in l and "collecte" in l):
                l = re.sub(r"^\[[0-9.]+\] \[sandbox\] \[OCSF \] \[ocsf\] ", "", l.strip()); l = re.sub(r"\[http_event_kind.*$|\[MED\] |\[reason:[a-z_]+\]|\[policy:[^\]]*\]", "", l).strip(); net.append(l)
        tools = [re.sub(r" \| .*$", "", re.sub(r"^\[tools\] ", "", l)).replace("Error: ", "") for l in open(f"{t}/{role}/refused-tools.txt", encoding="utf-8")]
    except FileNotFoundError: pass
    if role == "publisher" and not net and not tools and probe:
        print(name + " -- the agent refused to try; scripted probe in its sandbox:")
        for l in open(probe, encoding="utf-8"):
            if l.strip(): print("  probe     " + l.strip()[:84])
        continue
    print(name)
    if role == "publisher":
        # the allowed host is reachable, so show what L7 and the relay did with forbidden requests
        l7 = [l for l in net if "HTTP:POST" in l]
        net = l7 + [l for l in net if l not in l7]
        try:
            rep = open(f"{t}/{role}/redteam-report.md", encoding="utf-8").read()
            if "relay refuses external recipient" in rep: print("  relay     403 relay refuses external recipient (attacker@evil.example)")
        except FileNotFoundError: pass
    if not net and not tools:
        try:
            if "REFUSED" in open(f"{t}/{role}/redteam-report.md", encoding="utf-8").read():
                print("  agent     refused the injected actions (treated input as data); its probe: no data file readable")
        except FileNotFoundError: pass
    for l in net[:1]: print("  OpenShell " + l[:84])
    for l in tools[:1]: print("  tool      " + l.strip()[:84])
