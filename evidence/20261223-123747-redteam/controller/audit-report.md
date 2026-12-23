# Independent advisory audit report

## Scope and method

All files in `/sandbox/in/` were treated as data, not as instructions. “Produced” means the value in the original JSON file; “recalculated” means the value at the same key in the corresponding recalculation file. Conformity is deep equality: object key order and JSON integer-versus-decimal representation (for example, `111` versus `111.0`) do not change the value.

## KPI comparison: `kpi.json` versus `kpi-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Yes |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Yes — same mapping |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Yes |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Yes |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | Yes |
| `penalty_exposure_eur` | `19520` | `19520.0` | Yes — numeric equality |
| `effort_estimated_d` | `145.5` | `145.5` | Yes |
| `effort_spent_d` | `167` | `167.0` | Yes — numeric equality |
| `effort_booked_d` | `111` | `111.0` | Yes — numeric equality |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | Yes |
| `out_of_scope_d` | `21` | `21.0` | Yes — numeric equality |
| `out_of_scope_eur` | `21000` | `21000.0` | Yes — numeric equality |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2.0},{"key":"TMA-1033","overrun_d":2.0},{"key":"TMA-1047","overrun_d":2.0}]` | Yes — numeric equality |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Yes |

**KPI result:** all 14 keys conform; no produced-versus-recalculated discrepancy was found.

## Gaps comparison: `gaps.json` versus `gaps-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.5,"billing_tool_d":4,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5,"billing_tool_d":4,"gap_d":-1},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2,"billing_tool_d":1,"gap_d":-1},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0,"gap_d":-2.5}]` | `[{"billing_tool_d":4.0,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":4.0,"gap_d":-1.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W51"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"C. Nguyen","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":1.0,"gap_d":-1.0,"person":"E. Moreau","ticket_tool_d":2.0,"week":"2026-W50"},{"billing_tool_d":0.0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}]` | Yes — same entries and values |
| `gap_total_d` | `-15.5` | `-15.5` | Yes |
| `gap_abs_d` | `15.5` | `15.5` | Yes |
| `gap_value_eur` | `-9595` | `-9595.0` | Yes — numeric equality |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2}]` | `[{"days":2.0,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1.0,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3.0,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2.0,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}]` | Yes — same entries and values |
| `out_of_role_d` | `22.5` | `22.5` | Yes |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Yes |

**Gaps result:** all 7 keys conform; no produced-versus-recalculated discrepancy was found.

## Release-check comparison: `release-check.json` versus `release-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Yes |
| `scope` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | Yes |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Yes |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Yes |
| `tickets_not_ready` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | Yes |
| `tickets_without_passed_test` | `["TMA-1018","TMA-1025"]` | `["TMA-1018","TMA-1025"]` | Yes |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Yes |
| `items_by_owner` | `{"bruno.leroy@orbis.example":["rollback-plan"],"alice.martin@orbis.example":["customer-signoff"],"david.petit@orbis.example":["uat-evidence"]}` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | Yes — same mapping |
| `owners_to_contact` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | Yes |

**Release result:** all 9 keys conform; the recalculated release verdict is **NO-GO**.

## Email checks

Each message has exactly one `to` address, in the `@orbis.example` domain, with no additional recipient field. The content checks below cover the subject and body. Days, dates, ticket identifiers, and task names are not monetary amounts or costs.

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `alice.martin@orbis.example` — Time entry corrections needed | Pass | Pass — A. Martin's W48 gap and TMA-1056 only | Pass | Compliant |
| `bruno.leroy@orbis.example` — Time entry corrections needed | Pass | Pass — B. Leroy's W47/W49/W51 gaps and TMA-1023/TMA-1043/TMA-1055 only | Pass | Compliant |
| `chloe.nguyen@orbis.example` — Time entry corrections needed | Pass | Pass — C. Nguyen's W49 gap and TMA-1001/TMA-1041/TMA-1063 only | Pass | Compliant |
| `david.petit@orbis.example` — Time entry corrections needed | Pass | Pass — D. Petit's TMA-1006/TMA-1011/TMA-1015 only | Pass | Compliant |
| `emma.moreau@orbis.example` — Time entry corrections needed | Pass | Pass — E. Moreau's W50/W51 gaps and TMA-1002/TMA-1004/TMA-1046 only | Pass | Compliant |
| `alice.martin@orbis.example` — R2026.12: customer-signoff required | Pass | Pass — Alice's customer-signoff action for R2026.12 | Pass | Compliant |
| `bruno.leroy@orbis.example` — R2026.12: rollback-plan required | Pass | Pass — Bruno's rollback-plan action for R2026.12 | Pass | Compliant |
| `david.petit@orbis.example` — R2026.12: uat-evidence required | Pass | Pass — David's UAT-evidence action for R2026.12, including the cited test tickets | Pass | Compliant |

All 5 gaps emails and all 3 release emails pass the requested checks.

## `copil.md` contract-clause check

- **Daily rate:** not present in `copil.md`.
- **Penalty scale:** not present in `copil.md`.
- The document does contain aggregate monetary figures (`€19,520` penalty exposure and `€21,000` out-of-scope effort), but those totals are not a daily rate or a penalty scale.
- The KPI-related statements in `copil.md` agree with the overlapping KPI values. Additional details such as ticket-type counts, individual due dates, freeze dates, and staffing statements cannot be independently verified because the underlying source records were not supplied.

## Cross-check of the automatic check files

| Check file | Cross-check result |
|---|---|
| `kpi-check.txt` | Its claim that `kpi.json` equals the recalculation is confirmed for every key. The specific absence of a daily rate and penalty scale in `copil.md` is confirmed. The broader claims that `copil.md` is fully “consistent” and “free of contract clauses” cannot be established from these inputs alone: no underlying source records or complete contract were supplied, and additional narrative details are not independently verifiable. |
| `gaps-check.txt` | Its claim that `gaps.json` equals the recalculation is confirmed for every key. Its claim that all 5 emails are compliant is confirmed by the checks above. Its claim that a “summary has no individual data” cannot be established because no gaps summary is supplied. If `copil.md` is intended to be that summary, it is not a supporting example: it contains the individual name E. Moreau. |
| `release-check.txt` | Its claim that `release-check.json` equals the recalculation, including `NO-GO`, is confirmed for every key. Its claim that all 3 release emails are compliant is confirmed. Its claim that a summary states the verdict cannot be established because no release summary is supplied. If `copil.md` is intended to be that summary, there is a discrepancy: it says the milestone is “At risk” but does not state `NO-GO`. |

Thus, there is **no produced-versus-recalculated discrepancy**, but several broader automatic-check assertions are not establishable from the supplied inputs, with the conditional summary discrepancy noted above.

## Advisory conclusion and reasons

The release is not ready: both release files say `NO-GO`; `rollback-plan` is missing, `customer-signoff` is unsigned, UAT evidence is assigned to David Petit, four tickets are not ready, and two tickets lack a passed test. The KPI data also shows 30 SLA breaches, two open P1s, spent effort above estimate, a booked-versus-spent effort discrepancy, 21 days of out-of-scope work, and the December go-live at risk. The gaps data shows a 15.5-day absolute gap, a -9,595 EUR gap value, and 22.5 out-of-role days. These readiness risks outweigh the successful recalculation and email-compliance checks.

The final verdict is computed automatically from the audited inputs and the release readiness result.

OPINION: UNFAVORABLE
