#!/usr/bin/env python3
"""Replays a real orchestrateur.log as a terminal video: each line appears in order, waits are compressed
(real timestamps stay visible). Usage: rejouer_console.py <orchestrateur.log> <out.mp4> [title]"""
import re, subprocess, sys, tempfile
from datetime import datetime
from pathlib import Path

log, out = Path(sys.argv[1]), Path(sys.argv[2])
title = sys.argv[3] if len(sys.argv) > 3 else "lancer-guild.sh"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
mask = lambda s: re.sub(r"/home/[^/ ]+/hackathon-install/[^/ ]+/", "", re.sub(r"\b100\.\d+\.\d+\.\d+\b", "<model-host>", s))
lines = [mask(l.rstrip()) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]
stamp = lambda l: (lambda m: datetime.strptime(m.group(1), "%H:%M:%S") if m else None)(re.match(r"^\[(\d\d:\d\d:\d\d)\]", l))
times = [stamp(l) for l in lines]
for i, t in enumerate(times):  # lines without timestamp inherit the previous one
    if t is None: times[i] = times[i - 1] if i else datetime.strptime("00:00:00", "%H:%M:%S")
WINDOW, W = 22, 104
work = Path(tempfile.mkdtemp()); seg = []
for i in range(len(lines)):
    gap = (times[i + 1] - times[i]).total_seconds() if i + 1 < len(lines) else 4
    dur = min(4.0, max(0.7, gap / 40))  # ~40x, bounded
    shown = []
    for l in lines[max(0, i - WINDOW + 1): i + 1]:
        while len(l) > W: shown.append(l[:W]); l = "      " + l[W:]
        shown.append(l)
    (work / f"b{i:03d}.txt").write_text("\n".join(shown[-WINDOW:]) + "\n", encoding="utf-8")
    (work / f"h{i:03d}.txt").write_text(f"$ {title}    (real run, replayed ~40x; timestamps are real)", encoding="utf-8")
    v = work / f"s{i:03d}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0d1117:s=1280x720:d={dur}:r=25",
        "-vf", f"drawtext=fontfile={FONTB}:expansion=none:textfile={work}/h{i:03d}.txt:fontcolor=0x7fd1ff:fontsize=20:x=30:y=22,"
               f"drawbox=x=30:y=56:w=1220:h=2:color=0x2c3440:t=fill,"
               f"drawtext=fontfile={FONT}:expansion=none:textfile={work}/b{i:03d}.txt:fontcolor=0xd7f5d0:fontsize=17:line_spacing=8:x=30:y=72",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", v], check=True)
    seg.append(v)
(work / "list.txt").write_text("".join(f"file '{s}'\n" for s in seg))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", work / "list.txt", "-c", "copy", out], check=True)
print("OK", out, len(lines), "lines")
