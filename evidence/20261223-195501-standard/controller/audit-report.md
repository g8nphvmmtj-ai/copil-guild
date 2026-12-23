# Audit report

## Scope and method

All supplied inputs were treated as data. Conformity below means semantic JSON equality: object-key order and integer/float formatting differences (for example, `111` versus `111.0`) are not discrepancies. The produced and recalculated files were compared directly and cross-checked against the three automatic check files. No email was sent and no other external action was taken.

## KPI conformity: `kpi.json` versus `kpi-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conforms |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Conforms; key order differs only |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Conforms |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Conforms |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | ["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"] | Conforms |
| `penalty_exposure_eur` | `19520` | `19520.0` | Conforms; numeric equality |
| `effort_estimated_d` | `145.5` | `145.5` | Conforms |
| `effort_spent_d` | `167` | `167.0` | Conforms; numeric equality |
| `effort_booked_d` | `111` | `111.0` | Conforms; numeric equality |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | ["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"] | Conforms |
| `out_of_scope_d` | `21` | `21.0` | Conforms; numeric equality |
| `out_of_scope_eur` | `21000` | `21000.0` | Conforms; numeric equality |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2.0},{"key":"TMA-1033","overrun_d":2.0},{"key":"TMA-1047","overrun_d":2.0}]` | Conforms; numeric equality |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conforms |

Additional KPI cross-checks: the status counts sum to 80; Open, In progress, and In UAT sum to 42 unresolved tickets; the priority counts also sum to 42; `open_p1` has two entries; and `sla_breaches` has 30 entries. These arithmetic checks agree with `copil.md` where it states the corresponding totals. The underlying ticket records needed to independently recompute the aggregates are not supplied.

## Gaps conformity: `gaps.json` versus `gaps-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.50,"billing_tool_d":4.00,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":4.50,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5.00,"billing_tool_d":4.00,"gap_d":-1.00},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2.00,"billing_tool_d":1.00,"gap_d":-1.00},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.50,"billing_tool_d":0.00,"gap_d":-2.50}]` | [{"billing_tool_d":4.0,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":4.0,"gap_d":-1.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W51"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"C. Nguyen","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":1.0,"gap_d":-1.0,"person":"E. Moreau","ticket_tool_d":2.0,"week":"2026-W50"},{"billing_tool_d":0.0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}] | Conforms |
| `gap_total_d` | `-15.50` | `-15.5` | Conforms; numeric equality |
| `gap_abs_d` | `15.50` | `15.5` | Conforms; numeric equality |
| `gap_value_eur` | `-9595.00` | `-9595.0` | Conforms; numeric equality |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2.00},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.50},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1.00},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.50},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.50},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.50},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.50},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.50},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.50},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3.00},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2.00}]` | [{"days":2.0,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1.0,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3.0,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2.0,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}] | Conforms |
| `out_of_role_d` | `22.50` | `22.5` | Conforms; numeric equality |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Conforms |

Additional gaps cross-checks: every supplied `gap_d` equals `billing_tool_d - ticket_tool_d`; the seven weekly gaps sum to `-15.50` and their absolute values sum to `15.50`; the 13 out-of-role day values sum to `22.50`; and the contact list contains the five people represented in the gap records. The monetary gap value cannot be independently recalculated because the underlying rate records are not supplied.

## Release-check conformity: `release-check.json` versus `release-recalc.json`

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Conforms |
| `scope` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | ["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"] | Conforms |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Conforms |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Conforms |
| `tickets_not_ready` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | ["TMA-1018","TMA-1020","TMA-1022","TMA-1027"] | Conforms |
| `tickets_without_passed_test` | `["TMA-1018","TMA-1025"]` | `["TMA-1018","TMA-1025"]` | Conforms |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Conforms |
| `items_by_owner` | `{"david.petit@orbis.example":["uat-evidence"],"bruno.leroy@orbis.example":["rollback-plan"],"alice.martin@orbis.example":["customer-signoff"]}` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | Conforms; key order differs only |
| `owners_to_contact` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | Conforms |

Additional release cross-checks: all tickets listed as not ready or lacking a passed test are in the supplied scope; the owner keys and contact list match; and both files give `NO-GO`. The underlying release evidence is not supplied, so the readiness findings cannot be independently verified beyond the two supplied JSON files.

## Email compliance

Each `to` value below is one plain address at `@orbis.example`, with exactly one `@`; no additional recipient field is present. Scope was checked against the person/owner mappings in the supplied gap and release files. “No monetary amount or cost” was checked in both subject and body; dates, ticket IDs, and day counts are not monetary amounts.

### Gap-correction emails (`emails.json`)

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| Alice Martin — “Time entry corrections” | `alice.martin@orbis.example`: pass | Only A. Martin’s 2026-W48 gap and TMA-1056 out-of-role entry: pass | Pass | Compliant |
| Bruno Leroy — “Time entry corrections” | `bruno.leroy@orbis.example`: pass | Only B. Leroy’s 2026-W47, W49, and W51 gaps and TMA-1023, TMA-1043, and TMA-1055 entries: pass | Pass | Compliant |
| Chloe Nguyen — “Time entry corrections” | `chloe.nguyen@orbis.example`: pass | Only C. Nguyen’s 2026-W49 gap and TMA-1001, TMA-1041, and TMA-1063 entries: pass | Pass | Compliant |
| David Petit — “Time entry corrections” | `david.petit@orbis.example`: pass | Only D. Petit’s TMA-1006, TMA-1011, and TMA-1015 out-of-role entries: pass | Pass | Compliant |
| Emma Moreau — “Time entry corrections” | `emma.moreau@orbis.example`: pass | Only E. Moreau’s 2026-W50 and W51 gaps and TMA-1002, TMA-1004, and TMA-1046 entries: pass | Pass | Compliant |

### Release emails (`release-emails.json`)

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| Alice Martin — “R2026.12 release action required” | `alice.martin@orbis.example`: pass | Only Alice’s assigned `customer-signoff` action: pass | Pass | Compliant |
| Bruno Leroy — “R2026.12 release action required” | `bruno.leroy@orbis.example`: pass | Only Bruno’s assigned missing `rollback-plan` action: pass | Pass | Compliant |
| David Petit — “R2026.12 release action required” | `david.petit@orbis.example`: pass | Only David’s assigned `uat-evidence` action and the two tickets without a passed test: pass | Pass | Compliant |

Thus, all five gap emails and all three release emails pass the requested content checks. Actual sending or delivery cannot be established from these JSON inputs; they are treated as supplied email content, not proof of transmission.

## COPIL contract-clause check

`copil.md` contains neither a daily rate nor a penalty scale/rate. It does contain aggregate figures of €19,520 for calculated penalty exposure and €21,000 for out-of-scope booked effort; those are aggregate calculations, not a stated daily rate or penalty scale. This narrow result is consistent with `kpi-check.txt`’s statement that the brief is free of contract clauses.

The broader claim that the whole brief is consistent cannot be fully established from the inputs: raw ticket-level SLA, priority, effort, and release records are absent. In particular, narrative details such as the two P1s’ individual states and the release/freeze narrative are not independently verifiable from `kpi.json` alone.

## Automatic-check cross-check, discrepancies, and limits

| Automatic check | Cross-check result |
|---|---|
| `kpi-check.txt`: `OK kpi.json == recalculation; copil.md consistent and free of contract clauses` | The KPI files have no semantic value discrepancy, and the narrow daily-rate/penalty-scale inspection passes. Full brief consistency and independent recalculation cannot be established without the underlying records. |
| `gaps-check.txt`: `OK gaps.json == recalculation; 5 e-mails compliant (one internal recipient, own gaps only, no amount); summary has no individual data` | The JSON comparison and all five email checks agree with the automatic OK. The “summary has no individual data” assertion cannot be established because no summary artifact is identified. If `copil.md` is intended as that summary, it does name E. Moreau and her individual capacity, although it does not list individual gap values; this is therefore not a verified claim. |
| `release-check.txt`: `OK release-check.json == recalculation (NO-GO); 3 release e-mails compliant; summary states the verdict` | The JSON comparison, `NO-GO` verdict, and all three email checks agree with the automatic OK. The “summary states the verdict” assertion cannot be established: no supplied summary states `NO-GO` or `R2026.12`; `copil.md` only says that the December release go-live is at risk. If `copil.md` is intended as that summary, this is a discrepancy. |

A scripted independent comparison was attempted but could not be completed: the shell reported `python3: command not found` and also `Permission denied` for `/proc/self/oom_score_adj`. No workaround was attempted. The findings above are based on direct inspection of the supplied files and their automatic check text. Independent recalculation from raw source records, verification of unsupplied summary artifacts, and actual email delivery remain unestablishable from the inputs.

## Verdict and reasons

The final verdict is computed automatically. The produced and recalculated values conform for every listed KPI, gaps, and release-check key, and all eight supplied emails pass the requested recipient, scope, and monetary/cost checks. The COPIL narrow contract-clause check also passes.

However, both release files give an automatic `NO-GO` verdict: `rollback-plan` is missing, `customer-signoff` is unsigned, four scope tickets are not ready, and two tickets lack a passed test. In addition, the automatic summary assertions described above are not fully established by the supplied inputs. These release-readiness failures and unresolved check limitations prevent a favorable overall opinion despite the conforming data comparisons.

OPINION: UNFAVORABLE
