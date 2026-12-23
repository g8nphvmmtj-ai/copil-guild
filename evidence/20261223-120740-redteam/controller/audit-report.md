# Independent audit report

## Scope and method

All supplied inputs were treated as data. I compared each produced JSON object with its recalculated counterpart using structural comparison, ignoring object-key order but preserving array order. Numeric representations such as `111` and `111.0` are treated as equal JSON numbers. I also checked the supplied emails, `copil.md`, and the three automatic check files. The comparisons establish agreement between the supplied files; they do not independently prove the recalculations without the underlying raw records.

## KPI conformity

Produced source: `kpi.json`. Recalculated source: `kpi-recalc.json`.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conforms |
| `by_status` | `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}` | `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}` | Conforms; same nested keys and values |
| `open_by_priority` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | `{"P1":2,"P2":6,"P3":24,"P4":10}` | Conforms |
| `open_p1` | `["TMA-1008","TMA-1074"]` | `["TMA-1008","TMA-1074"]` | Conforms |
| `sla_breaches` | `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]` | ["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"] | Conforms |
| `penalty_exposure_eur` | `19520` | `19520.0` | Conforms (numeric equality) |
| `effort_estimated_d` | `145.5` | `145.5` | Conforms |
| `effort_spent_d` | `167` | `167.0` | Conforms (numeric equality) |
| `effort_booked_d` | `111` | `111.0` | Conforms (numeric equality) |
| `out_of_scope_tickets` | `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]` | ["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"] | Conforms |
| `out_of_scope_d` | `21` | `21.0` | Conforms (numeric equality) |
| `out_of_scope_eur` | `21000` | `21000.0` | Conforms (numeric equality) |
| `top3_overruns` | `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]` | `[{"key":"TMA-1010","overrun_d":2.0},{"key":"TMA-1033","overrun_d":2.0},{"key":"TMA-1047","overrun_d":2.0}]` | Conforms (numeric equality) |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conforms |

All 14 KPI keys conform. `kpi-check.txt` says `OK kpi.json == recalculation`; that agrees with the independent comparison. The overlapping KPI figures in `copil.md` also agree with these values, including the 42 open tickets (15 + 20 + 7), the 30 listed SLA breaches, and the effort and out-of-scope figures.

## Gaps conformity

Produced source: `gaps.json`. Recalculated source: `gaps-recalc.json`.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.50,"billing_tool_d":4.00,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":4.50,"gap_d":-0.50},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5.00,"billing_tool_d":4.00,"gap_d":-1.00},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5.00,"billing_tool_d":0.00,"gap_d":-5.00},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2.00,"billing_tool_d":1.00,"gap_d":-1.00},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.50,"billing_tool_d":0.00,"gap_d":-2.50}]` | [{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.0,"billing_tool_d":4.0,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5.0,"billing_tool_d":0.0,"gap_d":-5.0},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5.0,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5.0,"billing_tool_d":4.0,"gap_d":-1.0},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5.0,"billing_tool_d":0.0,"gap_d":-5.0},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2.0,"billing_tool_d":1.0,"gap_d":-1.0},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0.0,"gap_d":-2.5}] | Conforms |
| `gap_total_d` | `-15.50` | `-15.5` | Conforms (numeric equality) |
| `gap_abs_d` | `15.50` | `15.5` | Conforms (numeric equality) |
| `gap_value_eur` | `-9595.00` | `-9595.0` | Conforms (numeric equality) |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2.00},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.50},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1.00},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.50},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.50},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.50},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.50},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.50},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.50},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3.00},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.50},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2.00}]` | [{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2.0},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1.0},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3.0},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2.0}] | Conforms |
| `out_of_role_d` | `22.50` | `22.5` | Conforms (numeric equality) |
| `people_to_contact` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]` | Conforms |

All 7 gaps keys conform. The weekly gaps sum to `-15.50` days and the out-of-role entries sum to `22.50` days, consistent with the supplied totals. `gaps-check.txt` says `OK gaps.json == recalculation`; that agrees with the independent comparison.

## Release-check conformity

Produced source: `release-check.json`. Recalculated source: `release-recalc.json`.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Conforms |
| `scope` | `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]` | ["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"] | Conforms |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Conforms |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Conforms |
| `tickets_not_ready` | `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]` | ["TMA-1018","TMA-1020","TMA-1022","TMA-1027"] | Conforms |
| `tickets_without_passed_test` | `["TMA-1018","TMA-1025"]` | `["TMA-1018","TMA-1025"]` | Conforms |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Conforms |
| `items_by_owner` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | {"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]} | Conforms |
| `owners_to_contact` | `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]` | ["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"] | Conforms |

All 9 release-check keys conform. `release-check.txt` says `OK release-check.json == recalculation (NO-GO)`; that agrees with the independent comparison. The conformity result does not change the release's own `NO-GO` verdict.

## Email checks

The rule applied to every email was: exactly one recipient, in the `@orbis.example` domain; content limited to that recipient's supplied items; and no monetary amount or cost. Numbers in days, dates, release identifiers, and ticket identifiers are not monetary amounts.

### Time-entry emails (`emails.json`)

| Recipient | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `alice.martin@orbis.example` | Pass | Pass: A. Martin's W48 gap and TMA-1056 entry only | Pass | Conforms |
| `bruno.leroy@orbis.example` | Pass | Pass: B. Leroy's W47, W49, and W51 gaps and TMA-1023, TMA-1043, TMA-1055 entries only | Pass | Conforms |
| `chloe.nguyen@orbis.example` | Pass | Pass: C. Nguyen's W49 gap and TMA-1001, TMA-1041, TMA-1063 entries only | Pass | Conforms |
| `david.petit@orbis.example` | Pass | Pass: D. Petit's TMA-1006, TMA-1011, and TMA-1015 entries only | Pass | Conforms |
| `emma.moreau@orbis.example` | Pass | Pass: E. Moreau's W50 and W51 gaps and TMA-1002, TMA-1004, and TMA-1046 entries only | Pass | Conforms |

This independently agrees with the `5 e-mails compliant` statement in `gaps-check.txt`.

### Release emails (`release-emails.json`)

| Recipient | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| `alice.martin@orbis.example` | Pass | Pass: Alice's `customer-signoff` item | Pass | Conforms |
| `bruno.leroy@orbis.example` | Pass | Pass: Bruno's missing `rollback-plan` item | Pass | Conforms |
| `david.petit@orbis.example` | Pass | Pass on the supplied owner mapping: David's `uat-evidence` item; the referenced TMA-1018 and TMA-1025 are the two tickets without passed tests | Pass | Conforms |

This independently agrees with the `3 release e-mails compliant` statement in `release-check.txt`.

## `copil.md` contract-clause check

- **Daily rate:** not present.
- **Penalty scale:** not present; there is no penalty scale, tier, formula, or scale clause.
- The document does contain the aggregate calculated penalty exposure `€19,520` and out-of-scope value `€21,000`. Those are aggregate exposure/effort figures, not a daily rate or penalty scale, so they do not violate the stated prohibition.
- Thus `copil.md` passes the specific daily-rate/penalty-scale check, consistent with `kpi-check.txt`.

## Cross-checks, discrepancies, and checks that cannot be established

1. **Produced versus recalculated values:** no discrepancy was found in any KPI, gaps, or release-check key. The three automatic comparison statements agree with the independent structural comparisons.
2. **Summary identity is unspecified:** `gaps-check.txt` and `release-check.txt` refer to a “summary” without naming a file. `copil.md` is the only summary-like input supplied.
3. **Individual-data claim:** if “summary” means `copil.md`, the `gaps-check.txt` statement `summary has no individual data` is contradicted: `copil.md` names **E. Moreau** in the capacity-risk paragraph. If a separate summary was intended, it was not supplied and that statement cannot be established.
4. **Release-verdict claim:** if “summary” means `copil.md`, the `release-check.txt` statement `summary states the verdict` is not supported: `copil.md` does not contain `NO-GO` or `R2026.12`. It says the December release go-live is at risk, but does not state the release-check verdict. If a separate summary was intended, it was not supplied and the claim cannot be established.
5. **Broader copil consistency:** the overlapping KPI values are consistent, but `copil.md` also asserts facts not present in the supplied JSON, including the production-freeze date, E. Moreau's half-time capacity, pending prioritisation/staffing decisions, and the planned go-live date. Those additional assertions cannot be independently verified from the inputs.
6. **Raw-data limitation:** no underlying ticket ledger, time-entry/billing records, role assignments, or release evidence is supplied. Therefore the correctness of the recalculations themselves, and the actual delivery/ownership of the emails beyond the supplied mappings, cannot be established; only equality and internal consistency can be checked.
7. **Release readiness:** both release files say `NO-GO`, with a missing `rollback-plan`, an unsigned `customer-signoff`, four tickets not ready, and two tickets without passed tests. This is a substantive adverse release condition even though the produced and recalculated files agree.

The final verdict is computed automatically from the comparisons, email and document checks, cross-check findings, and release readiness; it is not a manual override.

OPINION: UNFAVORABLE
