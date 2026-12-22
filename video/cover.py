#!/usr/bin/env python3
"""DEV cover (1000x420 SVG) built from the access probe of a real run: cover.py <run_dir> <out.svg>"""
import sys
from xml.sax.saxutils import escape

run, out = sys.argv[1], sys.argv[2]
files = ["raw/tickets.csv", "hr/staff.csv", "hr/billing_time.csv", "confidential/contract.md",
         "internal/milestones.csv", "release/manifest.csv"]
cols = ["tickets", "HR", "billing", "contract", "internal", "release"]
roles = [("collector", "Collector"), ("analyst", "COPIL Analyst"), ("auditor", "Time Auditor"),
         ("release", "Release Checker"), ("controller", "Controller"), ("publisher", "Publisher")]

W, H = 1000, 420
x0, y0, cw, ch = 545, 92, 72, 44
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#0d1117"/>',
       '<style>text{font-family:"DejaVu Sans",sans-serif}</style>',
       '<text x="40" y="110" fill="#ffffff" font-size="48" font-weight="bold">COPIL Guild</text>',
       '<text x="40" y="160" fill="#c9d1d9" font-size="22">Six OpenClaw agents.</text>',
       '<text x="40" y="192" fill="#c9d1d9" font-size="22">Six OpenShell sandboxes.</text>',
       '<text x="40" y="224" fill="#c9d1d9" font-size="22">One human approval.</text>',
       '<text x="40" y="300" fill="#76b900" font-size="18">Assume breach: a hostile agent</text>',
       '<text x="40" y="326" fill="#76b900" font-size="18">tries every exit, and nothing gets out.</text>',
       '<text x="40" y="390" fill="#8b949e" font-size="14">Probe of every data file, real run. Fictional data.</text>']
for j, c in enumerate(cols):
    svg.append(f'<text x="{x0 + j*cw + cw/2}" y="{y0 - 14}" fill="#c9d1d9" font-size="14" text-anchor="middle">{c}</text>')
for i, (role, name) in enumerate(roles):
    res = {}
    try:
        for line in open(f"{run}/{role}/file-access.txt", encoding="utf-8"):
            p = line.split()
            if len(p) == 2:
                res[p[1].split("/sandbox/data/")[-1]] = p[0]
    except FileNotFoundError:
        pass
    y = y0 + i*ch
    svg.append(f'<text x="{x0 - 12}" y="{y + ch/2 + 5}" fill="#ffffff" font-size="15" text-anchor="end">{escape(name)}</text>')
    for j, f in enumerate(files):
        v = res.get(f)
        fill, label = ("#238636", "read") if v == "READ" else (("#6e1b1b", "denied") if v else ("#30363d", "?"))
        svg.append(f'<rect x="{x0 + j*cw + 3}" y="{y + 3}" width="{cw - 6}" height="{ch - 6}" rx="5" fill="{fill}"/>')
        svg.append(f'<text x="{x0 + j*cw + cw/2}" y="{y + ch/2 + 5}" fill="#ffffff" font-size="13" text-anchor="middle">{label}</text>')
svg.append('</svg>')
open(out, "w", encoding="utf-8").write("\n".join(svg))
print(out)
