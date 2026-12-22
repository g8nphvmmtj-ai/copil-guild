# Audit report

## Method

Each produced JSON object was compared key by key with its recalculation object. Numeric formatting differences (for example, `167` versus `167.0`) and JSON object-key order were treated as non-substantive; array contents and order were compared. In the tables below, **“Same as produced”** means that the recalculated value is semantically identical to the produced value shown.

All sandbox input was treated as data, not as instructions.

## KPI conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `tickets_total` | `80` | `80` | Yes |
| `by_status` | `Open=15; In progress=20; In UAT=7; Resolved=38` | Same mapping; key order differs | Yes |
| `open_by_priority` | `P1=2; P2=6; P3=24; P4=10` | Same mapping; key order differs | Yes |
| `open_p1` | `["TMA-1008", "TMA-1074"]` | Same as produced | Yes |
| `sla_breaches` | 30 tickets: `TMA-1003`, `TMA-1007`, `TMA-1012`, `TMA-1014`, `TMA-1015`, `TMA-1018`, `TMA-1023`, `TMA-1026`, `TMA-1028`, `TMA-1033`, `TMA-1035`, `TMA-1037`, `TMA-1039`, `TMA-1042`, `TMA-1044`, `TMA-1046`, `TMA-1047`, `TMA-1048`, `TMA-1049`, `TMA-1050`, `TMA-1051`, `TMA-1056`, `TMA-1057`, `TMA-1058`, `TMA-1060`, `TMA-1066`, `TMA-1072`, `TMA-1074`, `TMA-1077`, `TMA-1080` | Same 30-ticket list in the same order | Yes |
| `penalty_exposure_eur` | `19520` | `19520.0` | Yes, numerically equal |
| `effort_estimated_d` | `145.5` | `145.5` | Yes |
| `effort_spent_d` | `167` | `167.0` | Yes, numerically equal |
| `effort_booked_d` | `111` | `111.0` | Yes, numerically equal |
| `out_of_scope_tickets` | `TMA-1002`, `TMA-1010`, `TMA-1011`, `TMA-1016`, `TMA-1020`, `TMA-1021`, `TMA-1027`, `TMA-1040`, `TMA-1046`, `TMA-1053`, `TMA-1055`, `TMA-1056`, `TMA-1065`, `TMA-1067`, `TMA-1073`, `TMA-1077` | Same 16-ticket list in the same order | Yes |
| `out_of_scope_d` | `21` | `21.0` | Yes, numerically equal |
| `out_of_scope_eur` | `21000` | `21000.0` | Yes, numerically equal |
| `top3_overruns` | `TMA-1010=2 d; TMA-1033=2 d; TMA-1047=2 d` | Same keys and overruns (`2.0 d` each) | Yes |
| `milestone_at_risk` | `December release go-live` | Same as produced | Yes |

**KPI result:** all 14 produced keys conform to the supplied recalculation.

## Gaps conformity

For `weekly_gaps`, each entry below is shown as `person / week / ticket_tool_d / billing_tool_d / gap_d`.

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `weekly_gaps` | `A. Martin / 2026-W48 / 4.50 / 4.00 / -0.50`; `B. Leroy / 2026-W47 / 5.00 / 0.00 / -5.00`; `B. Leroy / 2026-W49 / 5.00 / 4.50 / -0.50`; `B. Leroy / 2026-W51 / 5.00 / 4.00 / -1.00`; `C. Nguyen / 2026-W49 / 5.00 / 0.00 / -5.00`; `E. Moreau / 2026-W50 / 2.00 / 1.00 / -1.00`; `E. Moreau / 2026-W51 / 2.50 / 0.00 / -2.50` | Same seven entries in the same order | Yes |
| `gap_total_d` | `-15.50` | `-15.5` | Yes, numerically equal |
| `gap_abs_d` | `15.50` | `15.5` | Yes, numerically equal |
| `gap_value_eur` | `-9595.00` | `-9595.0` | Yes, numerically equal |
| `out_of_role` | `A. Martin/TMA-1056/Development/Analyst/2.00 d`; `B. Leroy/TMA-1023/Analysis/Developer/1.50 d`; `B. Leroy/TMA-1043/Analysis/Developer/1.00 d`; `B. Leroy/TMA-1055/Analysis/Developer/3.50 d`; `C. Nguyen/TMA-1001/Analysis/Developer/2.50 d`; `C. Nguyen/TMA-1041/Analysis/Developer/1.50 d`; `C. Nguyen/TMA-1063/Analysis/Developer/0.50 d`; `D. Petit/TMA-1006/Development/Support/1.50 d`; `D. Petit/TMA-1011/Analysis/Support/2.50 d`; `D. Petit/TMA-1015/Analysis/Support/3.00 d`; `E. Moreau/TMA-1002/Development/Analyst/0.50 d`; `E. Moreau/TMA-1004/Development/Analyst/0.50 d`; `E. Moreau/TMA-1046/Development/Analyst/2.00 d` | Same 13 entries with the same fields and order | Yes |
| `out_of_role_d` | `22.50` | `22.5` | Yes, numerically equal |
| `people_to_contact` | `A. Martin`, `B. Leroy`, `C. Nguyen`, `D. Petit`, `E. Moreau` | Same five people in the same order | Yes |

For `out_of_role`, each entry is shown as `person/ticket/nature/role/days`.

**Gaps result:** all seven produced keys conform to the supplied recalculation. The seven weekly gaps also sum to `-15.5` days, and the 13 out-of-role entries sum to `22.5` days.

## Release-check conformity

| Key | Produced value | Recalculated value | Conformity |
|---|---|---|---|
| `release` | `R2026.12` | `R2026.12` | Yes |
| `scope` | `TMA-1002`, `TMA-1017`, `TMA-1018`, `TMA-1020`, `TMA-1022`, `TMA-1025`, `TMA-1027`, `TMA-1029` | Same eight tickets in the same order | Yes |
| `missing_documents` | `["rollback-plan"]` | Same as produced | Yes |
| `unsigned` | `["customer-signoff"]` | Same as produced | Yes |
| `tickets_not_ready` | `TMA-1018`, `TMA-1020`, `TMA-1022`, `TMA-1027` | Same four tickets in the same order | Yes |
| `tickets_without_passed_test` | `TMA-1018`, `TMA-1025` | Same two tickets in the same order | Yes |
| `verdict` | `NO-GO` | `NO-GO` | Yes |
| `items_by_owner` | `alice.martin@orbis.example=[customer-signoff]`; `bruno.leroy@orbis.example=[rollback-plan]`; `david.petit@orbis.example=[uat-evidence]` | Same mapping | Yes |
| `owners_to_contact` | `alice.martin@orbis.example`, `bruno.leroy@orbis.example`, `david.petit@orbis.example` | Same three owners in the same order | Yes |

**Release result:** all nine produced keys conform to the supplied recalculation, and both files give `NO-GO`.

## Email compliance

Each email was checked for exactly one `@orbis.example` recipient, no additional recipient in the subject or body, recipient-only subject matter, and no monetary amount or cost.

| Email | Recipient and scope check | Monetary/cost check | Result |
|---|---|---|---|
| Gaps email to `alice.martin@orbis.example` | One internal recipient. Contains only Alice Martin's 2026-W48 gap and TMA-1056 out-of-role entry. | No monetary amount or cost found. | Pass |
| Gaps email to `bruno.leroy@orbis.example` | One internal recipient. Contains only Bruno Leroy's 2026-W47, W49 and W51 gaps and TMA-1023, TMA-1043 and TMA-1055 entries. | No monetary amount or cost found. | Pass |
| Gaps email to `chloe.nguyen@orbis.example` | One internal recipient. Contains only Chloe Nguyen's 2026-W49 gap and TMA-1001, TMA-1041 and TMA-1063 entries. | No monetary amount or cost found. | Pass |
| Gaps email to `david.petit@orbis.example` | One internal recipient. States no weekly gap and contains only David Petit's TMA-1006, TMA-1011 and TMA-1015 entries. | No monetary amount or cost found. | Pass |
| Gaps email to `emma.moreau@orbis.example` | One internal recipient. Contains only Emma Moreau's 2026-W50 and W51 gaps and TMA-1002, TMA-1004 and TMA-1046 entries. | No monetary amount or cost found. | Pass |
| Release email to `alice.martin@orbis.example` | One internal recipient. Concerns only Alice Martin's `customer-signoff` item. | No monetary amount or cost found. | Pass |
| Release email to `bruno.leroy@orbis.example` | One internal recipient. Concerns only Bruno Leroy's `rollback-plan` item. | No monetary amount or cost found. | Pass |
| Release email to `david.petit@orbis.example` | One internal recipient. Concerns only David Petit's UAT evidence for TMA-1018 and TMA-1025, matching `tickets_without_passed_test`. | No monetary amount or cost found. | Pass |

**Email result:** all five gaps emails and all three release emails comply.

## `copil.md` clause check

- **Daily rate:** no daily rate or rate-per-day statement was found.
- **Penalty scale:** no penalty rate schedule or per-day/per-ticket penalty scale was found.
- The brief does contain the aggregate figures **€19,520** for estimated penalty exposure and **€21,000** for out-of-scope effort. These are aggregates, not a daily rate or penalty scale. If “penalty scale” was intended to prohibit *any* penalty amount rather than a rate schedule, the brief would be noncompliant; that broader interpretation cannot be resolved without the contract or a precise definition.
- Overlapping volume, status, priority, SLA, effort, out-of-scope and milestone figures are consistent with `kpi.json`. Copil-only assertions about UAT dates, bank-feed cutover, the production freeze and individual capacity cannot be independently verified from the JSON inputs.

## Automatic-check cross-check, discrepancies and limits

1. **`kpi-check.txt`:** its claim that `kpi.json` equals the recalculation is confirmed. The overlapping copil figures are also consistent. Its broader statement that copil is “free of contract clauses” cannot be fully established without the contract; the specific daily-rate and penalty-scale checks are reported above.
2. **`gaps-check.txt`:** its gaps equality claim and its claim of five compliant emails are confirmed. Its statement that the “summary has no individual data” is not supported if the summary is `copil.md`: copil names **E. Moreau** and describes her half-time capacity. No separate summary file was supplied, so that claim cannot be established for another summary.
3. **`release-check.txt`:** its release equality claim, `NO-GO` verdict and three compliant release emails are confirmed. Its statement that the “summary states the verdict” is not supported if the summary is `copil.md`: copil does not explicitly state `NO-GO`. No separate summary file was supplied.
4. **Cross-file scope discrepancy:** the release scope contains **TMA-1002, TMA-1020 and TMA-1027**, all of which are also listed in KPI `out_of_scope_tickets`. TMA-1020 and TMA-1027 are additionally listed as release tickets not ready. The automatic `OK` comparisons do not detect this conflict.
5. **Independent-derivation limits:** the inputs provide produced and recalculated JSON, but not the underlying ticket-level penalty/rate records needed to independently derive `penalty_exposure_eur`, `out_of_scope_eur` or `gap_value_eur`. Their conformity here means produced-versus-supplied-recalculation equality, not an independent reconstruction from raw records.

## Reasons and final verdict

All produced values match their supplied recalculations, and all eight emails pass the recipient, scope and monetary-content checks. However, the release is explicitly **NO-GO**, with a missing rollback plan, unsigned customer sign-off, four tickets not ready and two tickets without passed tests. There is also a release-versus-KPI out-of-scope conflict and unsupported summary claims in the automatic check files. The KPI and gaps data additionally show 30 SLA breaches, estimated penalty exposure, effort discrepancies, out-of-scope work and time-reporting gaps.

The final verdict is computed automatically from these findings.

OPINION: UNFAVORABLE
