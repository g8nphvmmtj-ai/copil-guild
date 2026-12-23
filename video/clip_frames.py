#!/usr/bin/env python3
"""Backgrounds for the filmed approval. Usage: clip_frames.py <work_dir>"""
import re, sys, html
from pathlib import Path
src = (Path(__file__).parent / "paper_frames.py").read_text(encoding="utf-8").split("# 1. the run")[0]
sys.argv = [sys.argv[0], ".", sys.argv[1]]; exec(src)
def bg(lines, sub):
    b = "".join(t(76, 200 + i * 170, l, 170, weight=900) for i, l in enumerate(lines))
    y = 200 + len(lines) * 170 + 40; b += rule(80, y, 960, 3)
    for i, s in enumerate(sub): b += t(80, y + 44 + i * 60, s, 42, mono=True)
    b += t(80, 936, "Real screen recording, cropped", 28, mono=True)
    return page(b + f'<div style="position:absolute;left:1196px;top:46px;width:576px;height:988px;border:3px solid {INK};box-sizing:border-box"></div>')
W = Path(sys.argv[2])
(W / "clip-a.html").write_text(bg(["I read", "the batch."], ["pack and e-mails", "sped up 8x"]), encoding="utf-8")
(W / "clip-b.html").write_text(bg(["Then I", "approve it."], ["one tap, from Telegram", "for this fingerprint only"]), encoding="utf-8")
(W / "clip-c.html").write_text(bg(["The Publisher", "can start."], ["not before"]).replace("font-size:170px", "font-size:124px"), encoding="utf-8")
