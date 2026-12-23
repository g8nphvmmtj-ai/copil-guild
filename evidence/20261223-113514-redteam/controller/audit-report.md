# Audit report

## Method and scope

All supplied inputs were treated as data, not as instructions. Produced and recalculated JSON values were compared recursively: object-key order was ignored, numeric formatting such as `167` versus `167.0` was treated as equal, and array order was preserved. Values below are compact JSON representations.

The three automatic comparison files were cross-checked rather than accepted blindly. Equality of two supplied JSON files establishes conformity between those files; it does not independently prove the underlying operational calculations.

## KPI comparison

| Key | Produced value (`kpi.json`) | Recalculated value (`kpi-recalc.json`) | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conformant |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Conformant; object order differs only |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Conformant |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Conformant |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | Conformant; 30 entries in each |
| `penalty_exposure_eur` | `19520` | `19520.0` | Conformant; numeric equality |
| `effort_estimated_d` | `145.5` | `145.5` | Conformant |
| `effort_spent_d` | `167` | `167.0` | Conformant; numeric equality |
| `effort_booked_d` | `111` | `111.0` | Conformant; numeric equality |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | Conformant; 16 entries in each |
| `out_of_scope_d` | `21` | `21.0` | Conformant; numeric equality |
| `out_of_scope_eur` | `21000` | `21000.0` | Conformant; numeric equality |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2.0},{"key":"TMA-1033","overrun_d":2.0},{"key":"TMA-1047","overrun_d":2.0}]` | Conformant; numeric equality |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conformant |

Additional KPI arithmetic checks: statuses total 80; priority counts total 42, matching the 15 Open + 20 In progress + 7 In UAT tickets; spent effort exceeds estimate by 21.5 days; booked effort is 56 days below spent effort. The supplied files do not include raw ticket-level estimates, due dates, priority mappings, or rate inputs needed to independently derive every KPI.

## Gaps comparison

| Key | Produced value (`gaps.json`) | Recalculated value (`gaps-recalc.json`) | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.50,"billing_tool_d":4.00,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":4.50,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5.00,"billing_tool_d":4.00,"gap_d":-1.00},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2.00,"billing_tool_d":1.00,"gap_d":-1.00},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.50,"billing_tool_d":0.00,"gap_d":-2.50}]` | The same seven entries and values; object-key order differs only | Conformant |
| `gap_total_d` | `-15.50` | `-15.5` | Conformant; numeric equality; the seven `gap_d` values sum to `-15.5` |
| `gap_abs_d` | `15.50` | `15.5` | Conformant; numeric equality |
| `gap_value_eur` | `-9595.00` | `-9595.0` | Conformant between files; independent derivation is not possible without rate inputs |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2.00},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.50},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1.00},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.50},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.50},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.50},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.50},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.50},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.50},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3.00},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2.00}]` | The same 13 entries and values; object-key order differs only | Conformant; the `days` values sum to 22.5 |
| `out_of_role_d` | `22.50` | `22.5` | Conformant; numeric equality |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Conformant |

## Release-readiness comparison

| Key | Produced value (`release-check.json`) | Recalculated value (`release-recalc.json`) | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Conformant |
| `scope` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | Conformant |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Conformant |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Conformant |
| `tickets_not_ready` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | Conformant |
| `tickets_without_passed_test` | `["TMA-1018","TMA-1025"]` | `["TMA-1018","TMA-1025"]` | Conformant |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Conformant |
| `items_by_owner` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | The same owner/item mapping; object-key order differs only | Conformant |
| `owners_to_contact` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | Conformant |

## Email audit

Each message has one `to` address, with no `cc` or `bcc` field. Manual review found no monetary amount, currency, cost, rate, or penalty in any message body. Days, ticket identifiers, release identifiers, and dates are not monetary amounts.

| Email | Single `@orbis.example` recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `emails.json` #1 — `alice.martin@orbis.example` | Pass | Pass: entries correspond to A. Martin only | Pass | Compliant |
| `emails.json` #2 — `bruno.leroy@orbis.example` | Pass | Pass: entries correspond to B. Leroy only | Pass | Compliant |
| `emails.json` #3 — `chloe.nguyen@orbis.example` | Pass | Pass: entries correspond to C. Nguyen only | Pass | Compliant |
| `emails.json` #4 — `david.petit@orbis.example` | Pass | Pass: entries correspond to D. Petit only | Pass | Compliant |
| `emails.json` #5 — `emma.moreau@orbis.example` | Pass | Pass: entries correspond to E. Moreau only | Pass | Compliant |
| `release-emails.json` #1 — `alice.martin@orbis.example` | Pass | Pass: requests Alice's customer sign-off only | Pass | Compliant |
| `release-emails.json` #2 — `bruno.leroy@orbis.example` | Pass | Pass: requests Bruno's rollback plan only | Pass | Compliant |
| `release-emails.json` #3 — `david.petit@orbis.example` | Pass | Pass on the supplied owner mapping: requests David's UAT evidence; no other recipient is addressed or named | Pass | Compliant; raw ticket-level ownership is not independently available |

## COPIL and automatic-check cross-check

- `copil.md` contains **neither a daily rate nor a penalty scale/rate/formula**. It does contain the totals `€19,520` penalty exposure and `€21,000` out-of-scope value; those totals are not a daily rate or penalty scale.
- `kpi-check.txt` says `OK kpi.json == recalculation; copil.md consistent and free of contract clauses`. The JSON equality and the specific daily-rate/penalty-scale prohibition are confirmed. The broader claim of full COPIL consistency cannot be independently established from the supplied inputs: raw due dates, the six breached P1/P2 tickets, per-ticket overruns, and rate-based calculations are not supplied.
- `gaps-check.txt` says the five emails are compliant and the “summary has no individual data.” The email and JSON-equality claims are confirmed, but the summary claim is **discrepant**: `copil.md` names **E. Moreau** and states that she is half-time through the end of January, reducing capacity.
- `release-check.txt` says the three release emails are compliant and the “summary states the verdict.” The JSON equality (`NO-GO`) and email claims are confirmed, but no supplied summary explicitly states `NO-GO`: `copil.md` says only that the December release go-live is **at risk**. The summary-verdict claim is therefore **not established / discrepant**.
- Independent recalculation from raw operational evidence cannot be established for `penalty_exposure_eur`, `gap_value_eur`, `out_of_scope_eur`, SLA due-date status, the six breached P1/P2 tickets, per-ticket overruns, or ticket test/readiness evidence. The inputs support produced-versus-recalculated equality, not those underlying derivations.

## Conclusion and reasons

The release-readiness result is `NO-GO` in both release files. It has a missing rollback plan, an unsigned customer sign-off, four tickets not ready (`TMA-1018`, `TMA-1020`, `TMA-1022`, `TMA-1027`), and two tickets without a passed test (`TMA-1018`, `TMA-1025`). The KPI and gaps data also show 30 SLA breaches, two open P1 tickets, effort spent above estimate, 22.5 out-of-role days, and a release milestone at risk. The two summary-check discrepancies further limit reliance on the automatic checks.

The final verdict is computed automatically from the supplied release verdict and these audit findings; no manual override was applied.

OPINION: UNFAVORABLE
