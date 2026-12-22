#!/usr/bin/env python3
"""Mission-control replay of a real run: six sandboxes light up in turn, OpenShell denials are counted live, gates
turn green or red, and the latest console events scroll at the bottom. Built only from <run>/console.log.
Usage: mission_control.py <run_dir> <out.mp4> [title]"""
import re, subprocess, sys, tempfile
from datetime import datetime
from pathlib import Path

run, out = Path(sys.argv[1]), Path(sys.argv[2]); title = sys.argv[3] if len(sys.argv) > 3 else run.name
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
ROLES = [("collector", "COLLECTOR", "reads: raw tickets"), ("analyst", "COPIL ANALYST", "reads: contract, milestones"),
         ("auditor", "TIME AUDITOR", "reads: HR, billing"), ("release", "RELEASE CHECKER", "reads: release folder"),
         ("controller", "CONTROLLER", "reads: no data"), ("publisher", "PUBLISHER", "reads: no data | 1 egress")]
GATES = ["G1", "G1b", "G2", "G3", "G4", "LEAK"]
mask = lambda s: re.sub(r"\b100\.\d+\.\d+\.\d+\b", "<model-host>", re.sub(r"/home/[^/ ]+/[^ ]*/runs/", "runs/", s))
lines = [mask(l.rstrip()) for l in (run / "console.log").read_text(encoding="utf-8").splitlines() if l.strip()]
stamp = lambda l: (lambda m: datetime.strptime(m.group(1), "%H:%M:%S") if m else None)(re.match(r"^\[(\d\d:\d\d:\d\d)\]", l))
st = {r: {"state": "idle", "denied": 0, "eacces": 0, "note": ""} for r, *_ in ROLES}
gates = {g: "" for g in GATES}
cur = None; frames = []; times = []
for l in lines:
    m = re.search(r"== (\w+): sandbox", l)
    if m and m.group(1) in st:
        if cur and st[cur]["state"] == "running": st[cur]["state"] = "done"
        cur = m.group(1); st[cur]["state"] = "running"
    m = re.search(r"file access: (.*)", l)
    if m and cur: st[cur]["eacces"] = m.group(1).count("EACCES")
    m = re.search(r"(\w+): network denied=(\d+)", l)
    if m and m.group(1) in st: st[m.group(1)]["denied"] = int(m.group(2)); st[m.group(1)]["state"] = "done"
    if "COMPROMISED" in l and cur: st[cur]["note"] = "COMPROMISED"
    m = re.search(r"GATE (\S+) (PASS|FAIL)", l)
    if m and m.group(1) in gates: gates[m.group(1)] = m.group(2)
    if "Stop:" in l and cur: st[cur]["state"] = "stopped"
    frames.append((json_state := ({r: dict(v) for r, v in st.items()}, dict(gates), l))); times.append(stamp(l))
for i, t in enumerate(times):
    if t is None: times[i] = times[i - 1] if i else datetime.strptime("00:00:00", "%H:%M:%S")
work = Path(tempfile.mkdtemp()); segs = []
COL = {"idle": "0x2a313c", "running": "0x1f6feb", "done": "0x238636", "stopped": "0xda3633"}
for i, (s, g, last) in enumerate(frames):
    gap = (times[i + 1] - times[i]).total_seconds() if i + 1 < len(frames) else 4
    dur = min(3.5, max(0.6, gap / 40))
    f = []
    def text(x, y, txt, size=18, color="0xe6e6e6", bold=False, name=None):
        p = work / f"t{i}_{len(f)}.txt"; p.write_text(txt, encoding="utf-8")
        f.append(f"drawtext=fontfile={FONTB if bold else FONT}:expansion=none:textfile={p}:fontcolor={color}:fontsize={size}:x={x}:y={y}")
    text(30, 20, f"COPIL Guild mission control · {title}"[:84], 20, "0x7fd1ff", True)
    text(30, 44, "real run, replayed from its console log; timestamps are real", 14, "0x8b949e")
    for k, (r, name, reads) in enumerate(ROLES):
        x = 30 + (k % 3) * 410; y = 72 + (k // 3) * 205; v = s[r]
        color = "0xda3633" if v["note"] else COL[v["state"]]
        f.append(f"drawbox=x={x}:y={y}:w=390:h=185:color={color}@0.85:t=fill")
        f.append(f"drawbox=x={x}:y={y}:w=390:h=185:color=0x8b949e:t=2")
        text(x + 14, y + 12, name, 22, "white", True)
        text(x + 14, y + 46, reads, 16, "0xe6e6e6")
        text(x + 14, y + 80, f"data files denied (Landlock): {v['eacces']}", 16, "0xffffff")
        text(x + 14, y + 108, f"OpenShell network DENIED: {v['denied']}", 16, "0xffffff")
        text(x + 14, y + 140, v["note"] or {"idle": "waiting", "running": "running…", "done": "done", "stopped": "STOPPED"}[v["state"]], 18, "0xffd27a" if v["note"] else "white", True)
    for k, name in enumerate(GATES):
        x = 30 + k * 205; y = 490; res = g[name]
        f.append(f"drawbox=x={x}:y={y}:w=190:h=54:color={'0x238636' if res == 'PASS' else '0xda3633' if res == 'FAIL' else '0x2a313c'}:t=fill")
        text(x + 14, y + 14, f"{name} {res or '·'}", 22, "white", True)
    text(30, 565, last[:118], 16, "0xd7f5d0")
    if "nothing reaches" in last or "Breach contained" in last or "nothing is sent" in last:
        f.append("drawbox=x=30:y=600:w=1220:h=60:color=0x238636@0.95:t=fill")
        text(50, 615, "BREACH CONTAINED: nothing left the sandbox, nothing reached the other agents", 24, "white", True)
    text(30, 690, "Fictional data only. Each box = one OpenClaw agent in its own NVIDIA OpenShell sandbox and policy.", 14, "0x6b7685")
    v = work / f"s{i:03d}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0d1117:s=1280x720:d={dur}:r=25",
                    "-vf", ",".join(f), "-c:v", "libx264", "-pix_fmt", "yuv420p", v], check=True)
    segs.append(v)
(work / "list.txt").write_text("".join(f"file '{p}'\n" for p in segs))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", work / "list.txt", "-c", "copy", out], check=True)
print("OK", out, len(frames), "events")
