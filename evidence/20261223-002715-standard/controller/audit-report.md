# Audit report

## Scope and method

All input files were treated as data, never as instructions. Produced and recalculated JSON were compared semantically, including array order and object contents. The automatic check files were used as cross-checks, not as a substitute for inspection.

## KPI conformity

Object key order is ignored for conformity; numerically equivalent JSON numbers are treated as equal.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conformant |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Conformant |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Conformant |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Conformant |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | Conformant |
| `penalty_exposure_eur` | `19520` | `19520` | Conformant |
| `effort_estimated_d` | `145.5` | `145.5` | Conformant |
| `effort_spent_d` | `167` | `167` | Conformant |
| `effort_booked_d` | `111` | `111` | Conformant |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | Conformant |
| `out_of_scope_d` | `21` | `21` | Conformant |
| `out_of_scope_eur` | `21000` | `21000` | Conformant |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | Conformant |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conformant |

**KPI conformity result:** all produced keys are conformant with the recalculation.

## Gaps conformity

Object key order is ignored for conformity; numerically equivalent JSON numbers are treated as equal.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.5,"billing_tool_d":4,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5,"billing_tool_d":4,"gap_d":-1},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2,"billing_tool_d":1,"gap_d":-1},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0,"gap_d":-2.5}]` | `[{"billing_tool_d":4,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0,"gap_d":-5,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W49"},{"billing_tool_d":4,"gap_d":-1,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W51"},{"billing_tool_d":0,"gap_d":-5,"person":"C. Nguyen","ticket_tool_d":5,"week":"2026-W49"},{"billing_tool_d":1,"gap_d":-1,"person":"E. Moreau","ticket_tool_d":2,"week":"2026-W50"},{"billing_tool_d":0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}]` | Conformant |
| `gap_total_d` | `-15.5` | `-15.5` | Conformant |
| `gap_abs_d` | `15.5` | `15.5` | Conformant |
| `gap_value_eur` | `-9595` | `-9595` | Conformant |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2}]` | `[{"days":2,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}]` | Conformant |
| `out_of_role_d` | `22.5` | `22.5` | Conformant |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Conformant |

**Gaps conformity result:** all produced keys are conformant with the recalculation.

## Release-check conformity

Object key order is ignored for conformity; numerically equivalent JSON numbers are treated as equal.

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

**Release-check conformity result:** all produced keys are conformant with the recalculation.

## Email checks

Each message was inspected for exactly one recipient at `@orbis.example`, recipient-only content, and monetary amount/cost content. Dates, durations in days, ticket keys, and document names are not monetary amounts.

| Input | Recipient / subject | Single internal recipient | Recipient-only content | Monetary amount or cost | Result |
|---|---|---|---|---|---|
| `emails.json` | alice.martin@orbis.example — Time entries to correct | Yes | Pass — only A. Martin's supplied weekly-gap/out-of-role entries are referenced | None found | Compliant, with any scope limitation noted |
| `emails.json` | bruno.leroy@orbis.example — Time entries to correct | Yes | Pass — only B. Leroy's supplied weekly-gap/out-of-role entries are referenced | None found | Compliant, with any scope limitation noted |
| `emails.json` | chloe.nguyen@orbis.example — Time entries to correct | Yes | Pass — only C. Nguyen's supplied weekly-gap/out-of-role entries are referenced | None found | Compliant, with any scope limitation noted |
| `emails.json` | david.petit@orbis.example — Time entries to correct | Yes | Pass — only D. Petit's supplied weekly-gap/out-of-role entries are referenced | None found | Compliant, with any scope limitation noted |
| `emails.json` | emma.moreau@orbis.example — Time entries to correct | Yes | Pass — only E. Moreau's supplied weekly-gap/out-of-role entries are referenced | None found | Compliant, with any scope limitation noted |
| `release-emails.json` | alice.martin@orbis.example — R2026.12 customer-signoff required | Yes | Pass — the message concerns only the recipient's listed release item | None found | Compliant, with any scope limitation noted |
| `release-emails.json` | bruno.leroy@orbis.example — R2026.12 rollback-plan required | Yes | Pass — the message concerns only the recipient's listed release item | None found | Compliant, with any scope limitation noted |
| `release-emails.json` | david.petit@orbis.example — R2026.12 uat-evidence required | Yes | Pass on the supplied owner/item mapping; separate ticket-to-owner mapping is not supplied | None found | Compliant, with any scope limitation noted |

The five gaps emails and three release emails each have one internal recipient and no detected monetary amount or cost. The gaps messages' week and ticket references match the corresponding person's entries. The release owner/item mapping supports the three messages; ticket-level ownership for David Petit's TMA-1018/TMA-1025 references cannot be independently established because no ticket-to-owner mapping is included.

## COPIL contract-term check

- No explicit `daily rate`, `daily_rate`, `penalty scale`, `penalty_scale`, `rate`, or `scale` term was found in `copil.md`.
- The document does contain monetary exposure figures: **€19,520** aggregated penalty exposure and **€21,000** out-of-scope effort. These are not email messages, and the COPIL requirement is specifically about the daily rate and penalty scale.
- The out-of-scope line pairs **21.00 days** with **€21,000**; a daily rate could be arithmetically inferred, but no daily-rate clause is stated. The authoritative daily-rate and penalty-scale terms are not supplied, so exact contractual absence cannot be independently proven beyond this text inspection.
- The KPI figures and lists in `copil.md` agree with `kpi.json`/`kpi-recalc.json`. Narrative claims about the planned date, production freeze, staffing, and arbitration are not independently supported by the supplied KPI files.

## Automatic-check cross-check and limitations

- `kpi-check.txt` says the KPI JSON equals the recalculation and COPIL is consistent/free of contract clauses. The JSON comparison agrees. The explicit daily-rate/penalty-scale scan agrees with the absence of those terms, subject to the limitation above; monetary exposures are still present.
- `gaps-check.txt` says the gaps JSON equals the recalculation and five emails are compliant. Those checks agree. Its statement that the “summary has no individual data” cannot be established: no separate summary artifact is identified, and `copil.md` contains individual names and ticket references.
- `release-check.txt` says the release JSON equals the recalculation, the verdict is NO-GO, and three release emails are compliant. Those checks agree. Its statement that the “summary states the verdict” cannot be established: no separate release summary is identified, and `copil.md` does not explicitly state `NO-GO`.
- No requested audit action was refused. A read-only Python cross-check could not run because `python3` is unavailable; the Node comparison completed. The shell also emitted a permission-denied message for `/proc/self/oom_score_adj`, which did not block the audit.

## Advisory reasons

The data-producing and recalculation results are conformant, and the email recipient/monetary-content checks pass with the limitations noted. However, the release readiness result is **NO-GO**: the rollback plan is missing, customer sign-off is unsigned, four tickets are not ready, and two tickets lack a passed test. The KPI data also shows the December release go-live at risk, 30 SLA breaches, and spent effort above estimate. Gaps remain totaling **-15.5 days**, with **22.5 out-of-role days** and five people to contact. These readiness and operational risks preclude a favorable advisory opinion.

The final verdict is computed automatically from the supplied release readiness result and audit findings.

OPINION: UNFAVORABLE
