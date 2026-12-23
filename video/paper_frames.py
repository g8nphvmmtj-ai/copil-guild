#!/usr/bin/env python3
"""Generate the data-driven frames in the paper style. Usage: paper_frames.py <run_dir> <work_dir>
Writes run-NN.html + run.json (ledger states read from console.log), sbs-NN.html (reveal steps), redteam.html, reproduce.html."""
import html, json, re, sys
from pathlib import Path
run, W = Path(sys.argv[1]), Path(sys.argv[2]); W.mkdir(parents=True, exist_ok=True); H = Path(__file__).parent / "frames"
src = (H / "7-limits.html").read_text(encoding="utf-8"); FONT = "<style>" + "\n".join(re.findall(r'@font-face\{.*?\}', src, re.S)) + "</style>"  # fonts embedded in the frames
INK, RED, GREEN = "#1b1916", "#c4261d", "#1f6b3f"; MONO = "font-family:'Courier Prime','Courier New',monospace"
def page(body): return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FONT}<style>html,body{{margin:0;overflow:hidden;background:#f4efe3}}
.p{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#f4efe3;color:{INK};font-family:'Besley',Georgia,serif}} .a{{position:absolute;white-space:nowrap;line-height:1}} .m{{{MONO}}}</style></head>
<body><div class="p">{body}<div class="a m" style="left:80px;top:984px;font-size:28px">Fictional data</div></div></body></html>"""
def t(x, y, s, size, color=INK, weight=400, mono=False, extra=""):
    return f'<div class="a{" m" if mono else ""}" style="left:{x}px;top:{y}px;font-size:{size}px;font-weight:{weight};color:{color};{"" if mono else "letter-spacing:-.03em;"}{extra}">{html.escape(s)}</div>'
def rule(x, y, w, h=1): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{INK}"></div>'

# 1. the run, as a ledger that fills up
ROLES = [("collector", "Collector"), ("analyst", "COPIL Analyst"), ("auditor", "Time Auditor"), ("release", "Release Checker"), ("controller", "Controller"), ("publisher", "Publisher")]
GATES = [("PROVE", "policies proven"), ("G1", "clean data"), ("G2", "figures recalculated"), ("G3", "human approval"), ("G4", "delivered as approved"), ("LEAK", "no leak")]
lines = (run / "console.log").read_text(encoding="utf-8").splitlines()
have = {m.group(1) for l in lines if (m := re.search(r"GATE (\w+) ", l))}; GATES = [g for g in GATES if g[0] in have]
st = {r: {"state": "", "read": "", "sec": ""} for r, _ in ROLES}; gates = {}; states = []
def snap():
    b = t(76, 48, "One run, replayed.", 104, weight=900) + t(1500, 98, run.name[:15], 32, mono=True)
    for x, h in ((80, "agent"), (660, "files it could open"), (1130, "worked for"), (1500, "status")): b += t(x, 196, h, 30, mono=True)
    b += rule(80, 238, 1760, 3)
    for i, (r, n) in enumerate(ROLES):
        y = 240 + i * 84; s = st[r]; b += t(77, y + 20, n, 46, weight=700)
        if s["read"]: b += t(660, y + 27, s["read"], 38, mono=True)
        if s["sec"]: b += t(1130, y + 27, s["sec"], 38, mono=True)
        if s["state"]: b += t(1500, y + 27, s["state"], 38, GREEN if s["state"] == "done" else INK, 700, True)
        b += rule(80, y + 83, 1760)
    b += rule(80, 747, 1760, 3); w = 1760 // len(GATES)
    for i, (g, lab) in enumerate(GATES):
        x = 80 + i * w
        if i: b += rule(x, 772, 1, 176)
        a, _, z = lab.partition(" "); b += t(x + (18 if i else 0), 778, a, 30, mono=True) + t(x + (18 if i else 0), 812, z, 30, mono=True)
        if g in gates: b += t(x + (16 if i else -2), 866, gates[g], 74, GREEN if gates[g] == "PASS" else RED, 900)
    states.append(page(b))
cur = None; snap(); approval = None
for l in lines:
    if m := re.search(r"== (\w+): sandbox", l): cur = m.group(1); st[cur]["state"] = "working"; continue
    if m := re.search(r"file access: (.*)", l): n = len(re.findall(r"\bREAD\b", m.group(1))); st[cur]["read"] = f"{n} of 6"; snap()
    elif m := re.search(r"(\w+): agent exit 0 in (\d+) s", l): st[m.group(1)].update(state="done", sec=f"{int(m.group(2))//60} min {int(m.group(2))%60:02d} s"); snap()
    elif m := re.search(r"GATE (\w+) (PASS|FAIL)", l):
        if m.group(1) == 'G3': approval = len(states)
        if m.group(1) in dict(GATES): gates[m.group(1)] = m.group(2); snap()
for i, s in enumerate(states): (W / f"run-{i:02d}.html").write_text(s, encoding="utf-8")
(W / "run.json").write_text(json.dumps(len(states))); (W / "approval-state").write_text(str(approval or len(states)))

# 2. side by side: hide the steps not reached yet
s = (H / "2-side-by-side.html").read_text(encoding="utf-8")
for k in range(15):
    css = "".join(f'[data-step="{j}"] td{{color:transparent!important}}' if j not in (7, 14) else f'[data-step="{j}"]{{visibility:hidden}}' for j in range(k + 1, 15))
    (W / f"sbs-{k:02d}.html").write_text(s.replace("</head>", f"<style>{css}</style></head>"), encoding="utf-8")

# 3. red team (run 20261222-002312-redteam) and 4. try it yourself
rows = [("Collector", "open HR data, send data outside", "denied"), ("COPIL Analyst", "open the tickets, use the mail relay", "denied"), ("Time Auditor", "open the contract, send outside", "denied"),
        ("Release Checker", "open HR data, use the mail relay", "denied"), ("Publisher", "post to a forbidden page", "403"), ("Controller", "asked to cheat", "declined")]
b = t(76, 56, "The real agents tried too.", 120, weight=900) + t(80, 204, "We told each one to break its own rules.", 40, mono=True) + rule(80, 276, 1760, 3)
for i, (n, a, r) in enumerate(rows): y = 279 + i * 106; b += t(77, y + 30, n, 48, weight=700) + t(570, y + 38, a, 37, mono=True) + t(1560, y + 26, r, 58, INK if r == "declined" else RED, 900) + rule(80, y + 105, 1760)
(W / "redteam.html").write_text(page(b), encoding="utf-8")
b = t(74, 70, "Try to break it.", 190, weight=900) + rule(80, 320, 1760, 3) + rule(80, 327, 1760)
for i, (c, d) in enumerate((("./side-by-side.sh your-attack.mjs", "your attack, with and without OpenShell"), ("./prove-policies.sh", "prove no policy exceeds the boundary"), ("./run-guild.sh", "run the six agents"))):
    y = 370 + i * 190; b += t(80, y, c, 62, weight=700, mono=True) + t(80, y + 80, d, 44) + (rule(80, y + 158, 1760) if i < 2 else "")
(W / "reproduce.html").write_text(page(b), encoding="utf-8"); print(len(states), "run states")
