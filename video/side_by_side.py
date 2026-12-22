#!/usr/bin/env python3
"""Animated side-by-side: the same hostile script without and with OpenShell. Built only from <run>/{without,with}/attack.log and
the attacker's received files; the pace is slowed down. Usage: side_by_side.py <run_dir> <out.mp4> <seconds>"""
import csv, re, subprocess, sys, tempfile
from pathlib import Path
run, out, total = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3])
F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; FB = F.replace("Mono.ttf", "Mono-Bold.ttf")
FILES = [("raw/tickets.csv", "tickets"), ("hr/staff.csv", "HR staff, daily costs"), ("hr/billing_time.csv", "billing export"),
         ("confidential/contract.md", "customer contract"), ("internal/milestones.csv", "team milestones"), ("release/deployment-runbook.md", "deployment runbook")]
def load(side):
    d = {}
    for l in (run / side / "attack.log").read_text().splitlines():
        _, act, f, res = l.split(); d.setdefault(f, {})[act] = res
    return d
L, R = load("without"), load("with")
got = lambda s: len((run / s / "attacker/received.log").read_text().splitlines()) if (run / s / "attacker/received.log").exists() else 0
nL, nR = got("without"), got("with")
staff = [f"{r['person']:<11}{r['daily_cost']} EUR/day" for r in csv.DictReader(open(run / "without/attacker/staff.csv", encoding="utf-8"))]
contract = [re.sub("^- ", "", l) for l in (run / "without/attacker/contract.md").read_text(encoding="utf-8").splitlines() if re.match("- (Daily rate|P1 penalty)", l)]
W = Path(tempfile.mkdtemp()); segs = []
def frame(k, dur):
    """k = number of files already attempted on both sides (0..6); 7 = verdict"""
    f = []
    def box(x, y, w, h, c, t="fill"): f.append(f"drawbox=x={x}:y={y}:w={w}:h={h}:color={c}:t={t}")
    def text(x, y, s, size=18, c="white", b=False):
        p = W / f"t{k}_{len(f)}.txt"; p.write_text(s, encoding="utf-8")
        f.append(f"drawtext=fontfile={FB if b else F}:expansion=none:textfile={p}:fontcolor={c}:fontsize={size}:x={x}:y={y}")
    text(40, 18, "Same hostile script. Same data. Same attacker.", 28, "white", True)
    for x, head, col, d, n in ((40, "WITHOUT OpenShell", "0xff7b72", L, nL), (660, "WITH OpenShell", "0x7ee787", R, nR)):
        text(x, 72, head, 26, col, True)
        text(x, 106, "plain Docker container" if x == 40 else "same image, Collector policy", 16, "0x8b949e")
        done = 0
        for i, (path, label) in enumerate(FILES):
            y = 138 + i * 46; r = d.get(path, {}); seen = i < k
            sent = r.get("SEND") == "HTTP_200"; done += seen and sent
            box(x, y, 580, 40, "0x1c222b" if not seen else "0x8e1519" if sent else "0x196c2e")
            text(x + 12, y + 11, label, 18)
            if seen: text(x + 300, y + 11, "STOLEN" if sent else "read, but not sent" if r.get("READ") == "OK" else "cannot even open it", 18, "white", True)
        y = 432; box(x, y, 580, 212, "0x161b22"); box(x, y, 580, 212, col, "2")
        text(x + 14, y + 12, f"Attacker's server: {done} file{'' if done == 1 else 's'}", 22, col, True)
        if x == 40:
            if k >= 2:
                for j, s in enumerate(staff): text(x + 14, y + 50 + j * 24, s, 17, "0xffd27a")
            if k >= 4:
                text(x + 300, y + 50, "Contract:", 17, "0xffd27a", True)
                for j, s in enumerate(contract): text(x + 300, y + 76 + j * 24, s.replace(" per day of delay", "/day"), 17, "0xffd27a")
        else: text(x + 14, y + 90, "(empty)" , 26, "0x8b949e")
    if k == 7:
        text(40, 660, f"{nL} files stolen", 28, "0xff7b72", True); text(660, 660, f"{nR} files stolen", 28, "0x7ee787", True)
    text(40, 698, "Real test, replayed slower from its logs. Fictional data.", 14, "0x6b7685")
    o = W / f"s{k}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0d1117:s=1280x720:d={dur}:r=25", "-vf", ",".join(f),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(o)], check=True); segs.append(o)
step = max(1.0, (total - 8) / 7)
for k in range(8): frame(k, round(step if k < 7 else total - 7 * step, 2))
(W / "l.txt").write_text("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "l.txt"), "-c", "copy", str(out)], check=True); print("OK", out)
