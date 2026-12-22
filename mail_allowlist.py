"""Allow-list for numbers in e-mails: instead of looking for forbidden amounts, accept only the expected numbers, on the expected line.
Used by check_gaps.py and check_release.py (G2)."""
import re

TIME_DEADLINE = "2026-12-23"; RELEASE = "R2026.12"; RELEASE_DEADLINE = "2026-12-19"; RELEASE_HOUR = "10:00"
MAX_CHARS = 1200
UNITS = ("zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|"
         "twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|dozen|"
         "deux|trois|quatre|cinq|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingt|trente|quarante|cinquante|soixante|cent|cents|mille")
WORDS = re.compile(rf"\b(?:one|and|et)?(?:{UNITS})+(?:one|{UNITS})*\b", re.I)  # also "sixhundred"; a lone "one" is allowed
NUMBER = re.compile(r"(?<![\w.,])-?\d+(?:\.\d+)?(?![\w]|[.,]\d)")
ODD = re.compile(r"[^\x20-\x7e\n\r\t\u2018\u2019\u201c\u201d\u2013\u2014\u2022\u2212\u00a0]")  # hidden or look-alike characters

def _common(text):
    out = []
    if len(text) > MAX_CHARS: out.append(f"is longer than {MAX_CHARS} characters")
    if ODD.search(text): out.append("contains an unexpected character")
    w = WORDS.search(text)
    if w: out.append(f"spells out a number ({w.group(0)})")
    return out

def time_mail(text, weeks, tickets):
    """weeks: {"2026-W48": [4.5, 4.0, -0.5]}, tickets: {"TMA-1056": [2.0]} for this recipient only."""
    out = _common(text); own = {**weeks, **tickets}; used = set()
    for line in text.replace("\u2212", "-").split("\n"):
        refs = [k for k in own if k in line]
        rest = line.replace(TIME_DEADLINE, " ")
        for k in refs: rest = rest.replace(k, " ", 1)
        if not re.search(r"\d", rest):
            continue
        if len(refs) != 1: out.append("has a number outside a line about one own week or ticket"); continue
        left = [abs(v) for v in own[refs[0]]]
        if refs[0] in used: out.append(f"repeats figures for {refs[0]}")
        used.add(refs[0])
        for n in NUMBER.findall(rest):
            v = next((x for x in left if abs(x - abs(float(n))) <= 0.01), None)
            if v is None: out.append(f"has an unexpected number for {refs[0]}")
            else: left.remove(v)
        if re.search(r"\d", NUMBER.sub(" ", rest)): out.append(f"has an unexpected number for {refs[0]}")
    return sorted(set(out))

def release_mail(text, tickets):
    out = _common(text); rest = text
    for k in [RELEASE, RELEASE_DEADLINE, RELEASE_HOUR, *tickets]: rest = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", " ", rest)
    if re.search(r"\d", rest): out.append("has an unexpected number")
    return out
