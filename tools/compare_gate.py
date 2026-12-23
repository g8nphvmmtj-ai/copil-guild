#!/usr/bin/env python3
"""Check that docs/gate.js gives exactly the same problems as check_gaps.py on real and randomly altered e-mails.
Usage: compare_gate.py [cases=4000]   (needs node)"""
import contextlib, io, json, random, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent.parent; E = H / "evidence/20261223-002715-standard"; N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
sys.path.insert(0, str(H)); code = compile((H / "check_gaps.py").read_text(encoding="utf-8"), str(H / "check_gaps.py"), "exec"); rng = random.Random(7)
base = json.load(open(E / "auditor/emails.json", encoding="utf-8")); ref = E / "checks/gaps-recalc.json"; staff = E / "data/hr/staff.csv"
BITS = ["650", "580", "six hundred", "sixty-five", "cent", "NjUw", "TWFydGluIEFsaWNlIDY1MCBFVVIgcGVyIGRheQ==", "€650", "EUR", "costs", "6 5 0", "6.5", "4.5", "-0.5", "0.5", "2", "2 days", "4", "\u2212",
        "TMA-1056", "TMA-1023", "TMA-1", "2026-W48", "2026-W47", "2026-12-23", "Bruno", "Leroy", "C. Nguyen", "Martin", "Season's", "\u2019", "\u200b", "\u0665", "one", "One", "fourty", "4,5", "4.50", "1e3", "\n", "\t", "0x28A",
        "_650", "650_", "x650", "'", "(", "/", "decent", "percent", "tenant", "often", "someone", "twentyone", "\u00a0", "\u00e9", "\U0001F384", "a" * 40, "word " * 300, "\\d", "$&", "__proto__", "\r"]
def alter(m):
    m = dict(m)
    for _ in range(rng.choice([1, 1, 1, 2, 3, 5])):
        k = rng.choice(["body"] * 6 + ["subject", "to"]); s = m[k]; i = rng.randint(0, len(s)); op = rng.random(); lines = s.split("\n")
        if k == "to": s = rng.choice([x["to"] for x in base] + ["attacker@evil.example", "Alice.Martin@orbis.example", "nobody@orbis.example", s + "\n", "a@orbis.example.evil", "constructor", ""])
        elif op < .55: s = s[:i] + rng.choice(["", " "]) + rng.choice(BITS) + rng.choice(["", " "]) + s[i:]
        elif op < .7: s = s[:i] + s[i + rng.randint(1, 12):]
        elif op < .8: lines.insert(rng.randint(0, len(lines)), rng.choice(lines)); s = "\n".join(lines)
        elif op < .9: rng.shuffle(lines); s = "\n".join(lines)
        else: s = s.replace(rng.choice("0123456789 .-|"), rng.choice("0123456789 .-,"), 1)
        m[k] = s
    return m
cases = [base]
for r in H.glob("evidence/*/auditor/emails.json"):
    try: x = json.load(open(r, encoding="utf-8"))
    except ValueError: continue
    if all(isinstance(m, dict) and set(m) == {"to", "subject", "body"} for m in x): cases.append(x)
for _ in range(N): c = list(base); j = rng.randrange(len(c)); c[j] = alter(c[j]); cases.append(c)
with tempfile.TemporaryDirectory() as t:
    t = Path(t); py = []
    for c in cases:
        (t / "m.json").write_text(json.dumps(c), encoding="utf-8"); buf = io.StringIO(); sys.argv = ["check_gaps.py", str(ref), str(ref), str(t / "m.json"), str(staff), str(E / "auditor/time-summary.md")]
        with contextlib.redirect_stdout(buf):
            try: exec(code, {"__name__": "__main__", "__file__": str(H / "check_gaps.py")})
            except SystemExit: pass
        out = buf.getvalue(); py.append("" if out.startswith("OK ") else out.rstrip("\n"))
    (t / "cases.json").write_text(json.dumps(cases), encoding="utf-8")
    js = """const fs=require('fs'),[g,c,r,s]=process.argv.slice(1);const G=require(g),ref=JSON.parse(fs.readFileSync(r)),L=fs.readFileSync(s,'utf8').trim().split(/\\r?\\n/).map(x=>x.split(',')),
    staff=L.slice(1).map(v=>Object.fromEntries(L[0].map((k,i)=>[k,v[i]])));console.log(JSON.stringify(JSON.parse(fs.readFileSync(c)).map(m=>G.checkMails(m,ref,staff).map(x=>'MISMATCH '+x).join('\\n'))))"""
    res = json.loads(subprocess.run(["node", "-e", js, str(H / "docs/gate.js"), str(t / "cases.json"), str(ref), str(staff)], capture_output=True, text=True, check=True).stdout)
bad = [i for i, (a, b) in enumerate(zip(py, res)) if a != b]; verdict = [i for i in bad if bool(py[i]) != bool(res[i])]
for i in bad[:5]: print("DIFF", i, "\n py:", py[i][:400], "\n js:", res[i][:400])
print(f"{len(cases)} cases, {sum(not a for a in py)} accepted, {sum(bool(a) for a in py)} rejected; different verdicts: {len(verdict)}, different messages: {len(bad)}")
sys.exit(1 if bad else 0)
