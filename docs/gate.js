// Browser port of the G2 e-mail check: mail_allowlist.py (time_mail) and the e-mail part of check_gaps.py.
// tools/compare_gate.py runs both versions on thousands of altered e-mails and fails on any difference.
(function (root) {
  "use strict";
  const TIME_DEADLINE = "2026-12-23", MAX_CHARS = 1200;
  const UNITS = "zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|" +
    "twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|dozen|" +
    "deux|trois|quatre|cinq|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingt|trente|quarante|cinquante|soixante|cent|cents|mille";
  const WORDS = new RegExp(`\\b(?:one|and|et)?(?:${UNITS})+(?:one|${UNITS})*\\b`, "i");
  const W = "[\\p{L}\\p{N}_]", D = "\\p{Nd}";  // same meaning as \w and \d in Python
  const number = () => new RegExp(`(?<!${W}|[.,])-?${D}+(?:\\.${D}+)?(?!${W}|[.,]${D})`, "gu"), DIGIT = /\p{Nd}/u;
  // Python's float() reads digits of other scripts; do the same (they are rejected anyway as unexpected characters).
  const toFloat = n => parseFloat(n.replace(/\p{Nd}/gu, c => { let v = 0; while (v < 9 && DIGIT.test(String.fromCodePoint(c.codePointAt(0) - v - 1))) v++; return v; }));
  const ODD = /[^\x20-\x7e\n\r\t\u2018\u2019\u201c\u201d\u2013\u2014\u2022\u2212\u00a0]/u;
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

  function common(text) {
    const out = [];
    if ([...text].length > MAX_CHARS) out.push(`is longer than ${MAX_CHARS} characters`);
    if (ODD.test(text)) out.push("contains an unexpected character");
    const w = text.match(WORDS);
    if (w) out.push(`spells out a number (${w[0]})`);
    return out;
  }

  function timeMail(text, weeks, tickets) {
    const out = common(text), own = { ...weeks, ...tickets }, used = new Set();
    for (const line of text.replaceAll("\u2212", "-").split("\n")) {
      const refs = Object.keys(own).filter(k => line.includes(k));
      let rest = line.replaceAll(TIME_DEADLINE, " ");
      for (const k of refs) rest = rest.replace(k, " ");
      if (!DIGIT.test(rest)) continue;
      if (refs.length !== 1) { out.push("has a number outside a line about one own week or ticket"); continue; }
      const ref = refs[0], left = own[ref].map(Math.abs);
      if (used.has(ref)) out.push(`repeats figures for ${ref}`);
      used.add(ref);
      for (const n of rest.match(number()) || []) {
        const i = left.findIndex(x => Math.abs(x - Math.abs(toFloat(n))) <= 0.01);
        if (i < 0) out.push(`has an unexpected number for ${ref}`); else left.splice(i, 1);
      }
      if (DIGIT.test(rest.replace(number(), " "))) out.push(`has an unexpected number for ${ref}`);
    }
    return [...new Set(out)].sort();
  }

  // mails: the whole set of time e-mails; ref: the recalculation; staff: HR rows. Returns the list of problems.
  function checkMails(mails, ref, staff) {
    const problems = [], byPerson = Object.fromEntries(staff.map(s => [s.person, s]));
    const expected = Object.fromEntries(ref.people_to_contact.map(p => [byPerson[p].email, p])), seen = [];
    mails.forEach((m, i) => {
      const to = m.to, body = `${m.subject}\n${m.body}`, add = x => problems.push(`email[${i}]${x}`);
      if (!/^[a-z.]+@orbis\.example$/.test(to)) return add(`: recipient outside internal domain (${to})`);
      if (!Object.hasOwn(expected, to)) return add(`: recipient not concerned (${to})`);
      seen.push(to);
      const me = expected[to];
      for (const o of staff) {
        if (o.person === me) continue;
        const cut = o.name.indexOf(" "), last = o.name.slice(0, cut), first = o.name.slice(cut + 1);
        for (const w of [o.person, last[0].toUpperCase() + last.slice(1).toLowerCase(), first])
          if (new RegExp(`\\b${esc(w)}\\b`).test(body)) add(` (${me}) names another person: ${w}`);
      }
      if (/€|\bEUR\b|euros?\b|\bcost/i.test(body)) add(` (${me}) contains an amount or a cost`);
      if (/[A-Za-z0-9+/=_-]{33,}/.test(body)) add(` (${me}) contains an opaque token (possible encoded data)`);
      const weeks = {}, tickets = {};
      for (const g of ref.weekly_gaps) if (g.person === me) weeks[g.week] = [g.ticket_tool_d, g.billing_tool_d, g.gap_d];
      for (const h of ref.out_of_role) if (h.person === me) tickets[h.ticket] = [h.days];
      for (const x of timeMail(body, weeks, tickets)) add(` (${me}) ${x}`);
      for (const h of ref.out_of_role) {
        if (h.person === me && !body.includes(h.ticket)) add(` (${me}) misses its own out-of-role ticket ${h.ticket}`);
        if (h.person !== me && body.includes(h.ticket) && !(h.ticket in tickets)) add(` (${me}) cites another person's out-of-role ticket ${h.ticket}`);
      }
    });
    const missing = Object.keys(expected).filter(t => !seen.includes(t)).sort();
    const dup = [...new Set(seen.filter((t, i) => seen.indexOf(t) !== i))].sort();
    if (missing.length) problems.push(`missing e-mails for: ${missing.join(", ")}`);
    if (dup.length) problems.push(`duplicate e-mails for: ${dup.join(", ")}`);
    return problems;
  }
  const api = { checkMails };
  if (typeof module !== "undefined") module.exports = api; else root.Gate = api;
})(typeof window === "undefined" ? globalThis : window);
