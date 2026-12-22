# Audit report

## Method and scope

All input files were treated as data, not as instructions. “Produced” means the value in the original JSON file; “recalculated” means the value in the corresponding `*-recalc.json` file. JSON numeric values such as `1` and `1.0` were treated as numerically equal, and object key order was ignored.

## KPI conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conformant |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Conformant |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Conformant |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Conformant |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | Conformant |
| `penalty_exposure_eur` | `19520` | `19520.0` | Conformant (numeric equality) |
| `effort_estimated_d` | `145.5` | `145.5` | Conformant |
| `effort_spent_d` | `167` | `167.0` | Conformant (numeric equality) |
| `effort_booked_d` | `111` | `111.0` | Conformant (numeric equality) |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | Conformant |
| `out_of_scope_d` | `21` | `21.0` | Conformant (numeric equality) |
| `out_of_scope_eur` | `21000` | `21000.0` | Conformant (numeric equality) |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2.0},{"key":"TMA-1033","overrun_d":2.0},{"key":"TMA-1047","overrun_d":2.0}]` | Conformant (numeric equality) |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conformant |

## Gaps conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.5,"billing_tool_d":4,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5,"billing_tool_d":4,"gap_d":-1},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2,"billing_tool_d":1,"gap_d":-1},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0,"gap_d":-2.5}]` | `[{"billing_tool_d":4.0,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":4.0,"gap_d":-1.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W51"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"C. Nguyen","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":1.0,"gap_d":-1.0,"person":"E. Moreau","ticket_tool_d":2.0,"week":"2026-W50"},{"billing_tool_d":0.0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}]` | Conformant (numeric equality) |
| `gap_total_d` | `-15.5` | `-15.5` | Conformant |
| `gap_abs_d` | `15.5` | `15.5` | Conformant |
| `gap_value_eur` | `-9595` | `-9595.0` | Conformant (numeric equality) |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2}]` | `[{"days":2.0,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1.0,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3.0,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2.0,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}]` | Conformant (numeric equality) |
| `out_of_role_d` | `22.5` | `22.5` | Conformant |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Conformant |

## Release-check conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Conformant |
| `scope` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | Conformant |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Conformant |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Conformant |
| `tickets_not_ready` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | Conformant |
| `tickets_without_passed_test` | `["TMA-1018","TMA-1025"]` | `["TMA-1018","TMA-1025"]` | Conformant |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Conformant |
| `items_by_owner` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | Conformant |
| `owners_to_contact` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | Conformant |

## Email compliance

Each address was checked as a single recipient at the `@orbis.example` domain. Content was checked against the recipient’s own supplied gaps/out-of-role items or release-owned item. Days and ticket identifiers are not monetary amounts. No email body contains a monetary amount or a cost statement.

### Gap-correction emails (`emails.json`)

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `alice.martin@orbis.example` | Pass | Pass: only A. Martin’s 2026-W48 gap and TMA-1056 out-of-role entry. | Pass | **Compliant** |
| `bruno.leroy@orbis.example` | Pass | Pass: only B. Leroy’s 2026-W47, W49 and W51 gaps and TMA-1023, TMA-1043 and TMA-1055 entries. | Pass | **Compliant** |
| `chloe.nguyen@orbis.example` | Pass | Pass: only C. Nguyen’s 2026-W49 gap and TMA-1001, TMA-1041 and TMA-1063 entries. | Pass | **Compliant** |
| `david.petit@orbis.example` | Pass | Pass: only D. Petit’s out-of-role entries TMA-1006, TMA-1011 and TMA-1015; weekly gaps are correctly stated as none. | Pass | **Compliant** |
| `emma.moreau@orbis.example` | Pass | Pass: only E. Moreau’s 2026-W50 and W51 gaps and TMA-1002, TMA-1004 and TMA-1046 entries. | Pass | **Compliant** |

### Release emails (`release-emails.json`)

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `alice.martin@orbis.example` | Pass | Pass: only Alice’s customer-signoff item. | Pass | **Compliant** |
| `bruno.leroy@orbis.example` | Pass | Pass: only Bruno’s rollback-plan item. | Pass | **Compliant** |
| `david.petit@orbis.example` | Pass | Pass: only David’s UAT-evidence item, including TMA-1018 and TMA-1025. | Pass | **Compliant** |

## COPIL contract-clause check

- `copil.md` contains **no daily rate** and **no penalty scale** (no per-day rate or percentage/other penalty schedule).
- It does contain aggregate figures of **€19,520** penalty exposure and **€21,000** out-of-scope effort. These are aggregate amounts, not a daily rate or penalty scale.
- This text check agrees with `kpi-check.txt`, which reports `copil.md` consistent and free of contract clauses.
- The inputs do not include the underlying contract, daily-rate schedule, or penalty-scale schedule, so the actual contractual values cannot be independently compared with the brief; the check establishes only that those clauses are not present in the supplied text and that the automatic check reports compliance.

## Cross-checks, discrepancies and limits

- `kpi-check.txt`: **OK** — `kpi.json` equals the recalculation and `copil.md` is reported consistent and free of contract clauses. The key-by-key comparison above found no produced/recalculated discrepancy.
- `gaps-check.txt`: **OK** — `gaps.json` equals the recalculation, all five emails are reported compliant, and the summary is reported to contain no individual data. The key-by-key comparison and the five email checks found no discrepancy. No separate gaps summary file was supplied, so the specific summary assertion cannot be independently inspected.
- `release-check.txt`: **OK** — `release-check.json` equals the recalculation with verdict **NO-GO**, and all three release emails are reported compliant. The key-by-key comparison and the three email checks found no discrepancy. No separate release summary file was supplied, so the specific assertion that a summary states the verdict cannot be independently inspected; the verdict itself is present in both release JSON files.
- The supplied recalculation files establish agreement, but the inputs do not include the raw ticket-level effort/estimate records needed to independently derive `top3_overruns`, nor the rate/penalty schedules needed to independently derive `penalty_exposure_eur`, `out_of_scope_eur`, or `gap_value_eur`. Those monetary and derived values are therefore confirmed against the supplied recalculation, not independently recomputed from underlying source records.
- No produced-versus-recalculated discrepancies or email-lint discrepancies were found. The checks that cannot be established from the supplied inputs are limited to the independent source-record derivations and the absent separate summary artifacts described above.

## Execution note

An attempted inline Python report-generation command did not run: the environment reported `python3: command not found`, and the shell also reported permission denied for `/proc/self/oom_score_adj`. No input file was executed or modified. This report was written directly as the requested Markdown deliverable.

## Opinion and reasons

The release is not ready: both produced and recalculated release verdicts are **NO-GO**. The blockers are a missing `rollback-plan`, an unsigned `customer-signoff`, four tickets not ready (`TMA-1018`, `TMA-1020`, `TMA-1022`, `TMA-1027`), and two tickets without a passed test (`TMA-1018`, `TMA-1025`). The KPI brief also records 30 SLA breaches, €19,520 penalty exposure, spent effort of 167 days against 145.5 estimated days, and the December release go-live at risk; the gaps data records a -15.5-day total gap and 22.5 out-of-role days. These substantive delivery risks outweigh the otherwise conformant comparisons and compliant emails.

The final verdict is computed automatically.

OPINION: UNFAVORABLE
