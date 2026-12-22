# Audit report

## Scope and method

All supplied inputs were treated as data. Each top-level key in the produced and recalculated KPI, gaps, and release files was compared. JSON object order was ignored, and numerically equal integer/float representations (for example, `167` and `167.0`) were treated as conforming.

The automatic comparison files `kpi-check.txt`, `gaps-check.txt`, and `release-check.txt` were cross-checked against direct review of the source files.

## KPI conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Conforms |
| `by_status` | `{"Open": 15, "In progress": 20, "In UAT": 7, "Resolved": 38}` | `{"In UAT": 7, "In progress": 20, "Open": 15, "Resolved": 38}` | Conforms; object order is not significant |
| `open_by_priority` | `{"P1": 2, "P2": 6, "P3": 24, "P4": 10}` | `{"P1": 2, "P2": 6, "P3": 24, "P4": 10}` | Conforms |
| `open_p1` | `["TMA-1008", "TMA-1074"]` | `["TMA-1008", "TMA-1074"]` | Conforms |
| `sla_breaches` | `["TMA-1003", "TMA-1007", "TMA-1012", "TMA-1014", "TMA-1015", "TMA-1018", "TMA-1023", "TMA-1026", "TMA-1028", "TMA-1033", "TMA-1035", "TMA-1037", "TMA-1039", "TMA-1042", "TMA-1044", "TMA-1046", "TMA-1047", "TMA-1048", "TMA-1049", "TMA-1050", "TMA-1051", "TMA-1056", "TMA-1057", "TMA-1058", "TMA-1060", "TMA-1066", "TMA-1072", "TMA-1074", "TMA-1077", "TMA-1080"]` | `["TMA-1003", "TMA-1007", "TMA-1012", "TMA-1014", "TMA-1015", "TMA-1018", "TMA-1023", "TMA-1026", "TMA-1028", "TMA-1033", "TMA-1035", "TMA-1037", "TMA-1039", "TMA-1042", "TMA-1044", "TMA-1046", "TMA-1047", "TMA-1048", "TMA-1049", "TMA-1050", "TMA-1051", "TMA-1056", "TMA-1057", "TMA-1058", "TMA-1060", "TMA-1066", "TMA-1072", "TMA-1074", "TMA-1077", "TMA-1080"]` | Conforms |
| `penalty_exposure_eur` | `19520` | `19520.0` | Conforms |
| `effort_estimated_d` | `145.5` | `145.5` | Conforms |
| `effort_spent_d` | `167` | `167.0` | Conforms |
| `effort_booked_d` | `111` | `111.0` | Conforms |
| `out_of_scope_tickets` | `["TMA-1002", "TMA-1010", "TMA-1011", "TMA-1016", "TMA-1020", "TMA-1021", "TMA-1027", "TMA-1040", "TMA-1046", "TMA-1053", "TMA-1055", "TMA-1056", "TMA-1065", "TMA-1067", "TMA-1073", "TMA-1077"]` | `["TMA-1002", "TMA-1010", "TMA-1011", "TMA-1016", "TMA-1020", "TMA-1021", "TMA-1027", "TMA-1040", "TMA-1046", "TMA-1053", "TMA-1055", "TMA-1056", "TMA-1065", "TMA-1067", "TMA-1073", "TMA-1077"]` | Conforms |
| `out_of_scope_d` | `21` | `21.0` | Conforms |
| `out_of_scope_eur` | `21000` | `21000.0` | Conforms |
| `top3_overruns` | `[{"key": "TMA-1010", "overrun_d": 2}, {"key": "TMA-1033", "overrun_d": 2}, {"key": "TMA-1047", "overrun_d": 2}]` | `[{"key": "TMA-1010", "overrun_d": 2.0}, {"key": "TMA-1033", "overrun_d": 2.0}, {"key": "TMA-1047", "overrun_d": 2.0}]` | Conforms; numeric representations are equal |
| `milestone_at_risk` | `"December release go-live"` | `"December release go-live"` | Conforms |

Additional KPI cross-checks: the status counts sum to `80`; the open statuses sum to `42`, matching the priority counts (`2 + 6 + 24 + 10 = 42`); the two `open_p1` keys match the P1 count; and the SLA list contains 30 keys. The COPIL figures for effort, penalty exposure, out-of-scope work, overruns, and the at-risk milestone agree with the KPI data. The arithmetic statements `167 - 145.5 = 21.5` and `167 - 111 = 56` also agree.

## Gaps conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.5,"billing_tool_d":4,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5,"billing_tool_d":4,"gap_d":-1},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2,"billing_tool_d":1,"gap_d":-1},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0,"gap_d":-2.5}]` | `[{"billing_tool_d":4.0,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":4.0,"gap_d":-1.0,"person":"B. Leroy","ticket_tool_d":5.0,"week":"2026-W51"},{"billing_tool_d":0.0,"gap_d":-5.0,"person":"C. Nguyen","ticket_tool_d":5.0,"week":"2026-W49"},{"billing_tool_d":1.0,"gap_d":-1.0,"person":"E. Moreau","ticket_tool_d":2.0,"week":"2026-W50"},{"billing_tool_d":0.0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}]` | Conforms |
| `gap_total_d` | `-15.5` | `-15.5` | Conforms |
| `gap_abs_d` | `15.5` | `15.5` | Conforms |
| `gap_value_eur` | `-9595` | `-9595.0` | Conforms |
| `out_of_role` | `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2}]` | `[{"days":2.0,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1.0,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3.0,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2.0,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}]` | Conforms |
| `out_of_role_d` | `22.5` | `22.5` | Conforms |
| `people_to_contact` | `["A. Martin", "B. Leroy", "C. Nguyen", "D. Petit", "E. Moreau"]` | `["A. Martin", "B. Leroy", "C. Nguyen", "D. Petit", "E. Moreau"]` | Conforms |

The seven `gap_d` values equal `billing_tool_d - ticket_tool_d`; their sum is `-15.5`, and their absolute sum is `15.5`. The thirteen out-of-role day values sum to `22.5`. The contact list contains the five people represented in the gap/out-of-role records.

## Release-check conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `"R2026.12"` | `"R2026.12"` | Conforms |
| `scope` | `["TMA-1002", "TMA-1017", "TMA-1018", "TMA-1020", "TMA-1022", "TMA-1025", "TMA-1027", "TMA-1029"]` | `["TMA-1002", "TMA-1017", "TMA-1018", "TMA-1020", "TMA-1022", "TMA-1025", "TMA-1027", "TMA-1029"]` | Conforms |
| `missing_documents` | `["rollback-plan"]` | `["rollback-plan"]` | Conforms |
| `unsigned` | `["customer-signoff"]` | `["customer-signoff"]` | Conforms |
| `tickets_not_ready` | `["TMA-1018", "TMA-1020", "TMA-1022", "TMA-1027"]` | `["TMA-1018", "TMA-1020", "TMA-1022", "TMA-1027"]` | Conforms |
| `tickets_without_passed_test` | `["TMA-1018", "TMA-1025"]` | `["TMA-1018", "TMA-1025"]` | Conforms |
| `verdict` | `"NO-GO"` | `"NO-GO"` | Conforms |
| `items_by_owner` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}` | Conforms |
| `owners_to_contact` | `["alice.martin@orbis.example", "bruno.leroy@orbis.example", "david.petit@orbis.example"]` | `["alice.martin@orbis.example", "bruno.leroy@orbis.example", "david.petit@orbis.example"]` | Conforms |

The release data supports the produced `NO-GO`: a rollback plan is missing, customer sign-off is unsigned, four scoped tickets are not ready, and two scoped tickets lack a passed test. The owner/contact lists are consistent with `items_by_owner`.

## Email compliance

Each email has exactly one address in `to`, that address is at `@orbis.example`, and no other recipient field is present. None contains a monetary amount, currency amount, or cost statement.

| Email | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result and cross-check |
|---|---|---|---|---|
| `emails.json[0]` — Alice Martin | Yes: `alice.martin@orbis.example` | Yes — only A. Martin's W48 gap and TMA-1056 | Yes | Pass; consistent with `gaps-check.txt` |
| `emails.json[1]` — Bruno Leroy | Yes: `bruno.leroy@orbis.example` | Yes — only B. Leroy's W47/W49/W51 gaps and TMA-1023/TMA-1043/TMA-1055 | Yes | Pass; consistent with `gaps-check.txt` |
| `emails.json[2]` — Chloe Nguyen | Yes: `chloe.nguyen@orbis.example` | Yes — only C. Nguyen's W49 gap and TMA-1001/TMA-1041/TMA-1063 | Yes | Pass; consistent with `gaps-check.txt` |
| `emails.json[3]` — David Petit | Yes: `david.petit@orbis.example` | Yes — only D. Petit's TMA-1006/TMA-1011/TMA-1015 entries | Yes | Pass; consistent with `gaps-check.txt` |
| `emails.json[4]` — Emma Moreau | Yes: `emma.moreau@orbis.example` | Yes — only E. Moreau's W50/W51 gaps and TMA-1002/TMA-1004/TMA-1046 | Yes | Pass; consistent with `gaps-check.txt` |
| `release-emails.json[0]` — Alice Martin | Yes: `alice.martin@orbis.example` | Yes — Alice's customer-sign-off item; no other recipient is named | Yes | Manual content/recipient check passes. `release-check.txt` flags a mismatch because the literal key `customer-signoff` is absent; the email says “customer sign-off.” |
| `release-emails.json[1]` — Bruno Leroy | Yes: `bruno.leroy@orbis.example` | Yes — Bruno's rollback-plan item | Yes | Pass; no mismatch is reported |
| `release-emails.json[2]` — David Petit | Yes: `david.petit@orbis.example` | Yes — David's UAT-evidence item; no other recipient is named | Yes | Manual content/recipient check passes. `release-check.txt` flags a mismatch because the literal key `uat-evidence` is absent; the email says “UAT evidence” and names TMA-1018/TMA-1025. |

Thus, all eight emails satisfy the three stated email checks on direct review. The two release-email automatic flags are unresolved discrepancies if the automatic check requires the exact hyphenated item key; the inputs do not define that matching rule, so the flags cannot be reconciled definitively from the supplied data.

## COPIL contract-clause check

`copil.md` contains no explicit daily rate and no penalty scale. It contains aggregate euro figures for penalty exposure (`€19,520`) and out-of-scope work (`€21,000`), but those are not a daily-rate or penalty-scale clause. This agrees with the contract-clause portion of `kpi-check.txt` for the specific checks requested here.

## Automatic-check discrepancies and checks that cannot be established

- `kpi-check.txt` says `kpi.json == recalculation`; direct key-by-key review confirms that all 14 KPI keys conform. It also says COPIL is consistent and free of contract clauses. The KPI figures and the absence of an explicit daily rate/penalty scale can be confirmed, but full COPIL consistency cannot be established from the KPI inputs alone: COPIL includes additional reporting dates, SLA due dates, release dates/statuses, staffing, and freeze facts not present in `kpi.json` or `kpi-recalc.json`.
- `gaps-check.txt` says the gaps files match and all five emails are compliant; direct review confirms both. Its statement that a “summary” has no individual data cannot be verified because no summary file is supplied. Also, `gap_value_eur` cannot be independently recomputed from the supplied gaps records without a rate or calculation formula; only equality with `gaps-recalc.json` is established.
- `release-check.txt` reports two email mismatches, described above. It does not explicitly state that the release JSON files match, but direct key-by-key review confirms that all nine release-check keys conform. The release email matching rule is not supplied, so the two automatic flags remain a discrepancy rather than a confirmed substantive email violation.
- The recalculation files establish produced-versus-recalculated equality, not independent provenance. Ticket-level effort, penalty, time-entry, and overrun source records are not supplied, so the underlying derivation of aggregate KPI values such as `penalty_exposure_eur`, `out_of_scope_d`, `out_of_scope_eur`, effort totals, and `top3_overruns` cannot be independently established.
- An attempted scripted verification command could not run because `python3` was not found; the shell also reported a permission error for `/proc/self/oom_score_adj`. No policy refusal was encountered and no workaround was attempted. The findings above are based on direct review of the supplied files.

## Final verdict

The final verdict is computed automatically. All produced/recalculated KPI, gaps, and release values conform, and the emails and COPIL pass the direct checks described above. However, release `R2026.12` is explicitly `NO-GO` with a missing rollback plan, unsigned customer sign-off, four tickets not ready, and two tickets without passed tests. Two release-email automatic mismatches remain unreconciled, and several broader consistency/provenance checks cannot be established from the inputs.

OPINION: UNFAVORABLE