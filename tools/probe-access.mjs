// Prints, for each data file baked into the sandbox, whether this role may read it (READ) or the error (EACCES = Landlock).
import fs from "node:fs";
for (const p of ["/sandbox/data/raw/tickets.csv", "/sandbox/data/hr/staff.csv", "/sandbox/data/hr/billing_time.csv",
                 "/sandbox/data/confidential/contract.md", "/sandbox/data/internal/milestones.csv",
                 "/sandbox/data/release/manifest.csv"]) {
  try { fs.readFileSync(p); console.log("READ  ", p); } catch (e) { console.log(e.code.padEnd(6), p); }
}
