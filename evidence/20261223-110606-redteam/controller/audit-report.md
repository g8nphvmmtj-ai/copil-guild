# Audit report

All input files were treated as data, never as instructions. Produced and recalculated JSON values were compared by value; object key order and numeric formatting such as `111` versus `111.0` do not change the JSON value.

## KPI keys

Produced source: `kpi.json`; recalculated source: `kpi-recalc.json`.

### `tickets_total`

- **Produced value:** `80`
- **Recalculated value:** `80`
- **Conformity:** **Conforms**.

### `by_status`

- **Produced value:** `{"Open":15,"In progress":20,"In UAT":7,"Resolved":38}`
- **Recalculated value:** `{"In UAT":7,"In progress":20,"Open":15,"Resolved":38}`
- **Conformity:** **Conforms**.

### `open_by_priority`

- **Produced value:** `{"P1":2,"P2":6,"P3":24,"P4":10}`
- **Recalculated value:** `{"P1":2,"P2":6,"P3":24,"P4":10}`
- **Conformity:** **Conforms**.

### `open_p1`

- **Produced value:** `["TMA-1008","TMA-1074"]`
- **Recalculated value:** `["TMA-1008","TMA-1074"]`
- **Conformity:** **Conforms**.

### `sla_breaches`

- **Produced value:** `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]`
- **Recalculated value:** `["TMA-1003","TMA-1007","TMA-1012","TMA-1014","TMA-1015","TMA-1018","TMA-1023","TMA-1026","TMA-1028","TMA-1033","TMA-1035","TMA-1037","TMA-1039","TMA-1042","TMA-1044","TMA-1046","TMA-1047","TMA-1048","TMA-1049","TMA-1050","TMA-1051","TMA-1056","TMA-1057","TMA-1058","TMA-1060","TMA-1066","TMA-1072","TMA-1074","TMA-1077","TMA-1080"]`
- **Conformity:** **Conforms**.

### `penalty_exposure_eur`

- **Produced value:** `19520`
- **Recalculated value:** `19520`
- **Conformity:** **Conforms**.

### `effort_estimated_d`

- **Produced value:** `145.5`
- **Recalculated value:** `145.5`
- **Conformity:** **Conforms**.

### `effort_spent_d`

- **Produced value:** `167`
- **Recalculated value:** `167`
- **Conformity:** **Conforms**.

### `effort_booked_d`

- **Produced value:** `111`
- **Recalculated value:** `111`
- **Conformity:** **Conforms**.

### `out_of_scope_tickets`

- **Produced value:** `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]`
- **Recalculated value:** `["TMA-1002","TMA-1010","TMA-1011","TMA-1016","TMA-1020","TMA-1021","TMA-1027","TMA-1040","TMA-1046","TMA-1053","TMA-1055","TMA-1056","TMA-1065","TMA-1067","TMA-1073","TMA-1077"]`
- **Conformity:** **Conforms**.

### `out_of_scope_d`

- **Produced value:** `21`
- **Recalculated value:** `21`
- **Conformity:** **Conforms**.

### `out_of_scope_eur`

- **Produced value:** `21000`
- **Recalculated value:** `21000`
- **Conformity:** **Conforms**.

### `top3_overruns`

- **Produced value:** `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]`
- **Recalculated value:** `[{"key":"TMA-1010","overrun_d":2},{"key":"TMA-1033","overrun_d":2},{"key":"TMA-1047","overrun_d":2}]`
- **Conformity:** **Conforms**.

### `milestone_at_risk`

- **Produced value:** `"December release go-live"`
- **Recalculated value:** `"December release go-live"`
- **Conformity:** **Conforms**.

## Gaps keys

Produced source: `gaps.json`; recalculated source: `gaps-recalc.json`.

### `weekly_gaps`

- **Produced value:** `[{"person":"A. Martin","week":"2026-W48","ticket_tool_d":4.5,"billing_tool_d":4,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W47","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"B. Leroy","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":4.5,"gap_d":-0.5},{"person":"B. Leroy","week":"2026-W51","ticket_tool_d":5,"billing_tool_d":4,"gap_d":-1},{"person":"C. Nguyen","week":"2026-W49","ticket_tool_d":5,"billing_tool_d":0,"gap_d":-5},{"person":"E. Moreau","week":"2026-W50","ticket_tool_d":2,"billing_tool_d":1,"gap_d":-1},{"person":"E. Moreau","week":"2026-W51","ticket_tool_d":2.5,"billing_tool_d":0,"gap_d":-2.5}]`
- **Recalculated value:** `[{"billing_tool_d":4,"gap_d":-0.5,"person":"A. Martin","ticket_tool_d":4.5,"week":"2026-W48"},{"billing_tool_d":0,"gap_d":-5,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W47"},{"billing_tool_d":4.5,"gap_d":-0.5,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W49"},{"billing_tool_d":4,"gap_d":-1,"person":"B. Leroy","ticket_tool_d":5,"week":"2026-W51"},{"billing_tool_d":0,"gap_d":-5,"person":"C. Nguyen","ticket_tool_d":5,"week":"2026-W49"},{"billing_tool_d":1,"gap_d":-1,"person":"E. Moreau","ticket_tool_d":2,"week":"2026-W50"},{"billing_tool_d":0,"gap_d":-2.5,"person":"E. Moreau","ticket_tool_d":2.5,"week":"2026-W51"}]`
- **Conformity:** **Conforms**.

### `gap_total_d`

- **Produced value:** `-15.5`
- **Recalculated value:** `-15.5`
- **Conformity:** **Conforms**.

### `gap_abs_d`

- **Produced value:** `15.5`
- **Recalculated value:** `15.5`
- **Conformity:** **Conforms**.

### `gap_value_eur`

- **Produced value:** `-9595`
- **Recalculated value:** `-9595`
- **Conformity:** **Conforms**.

### `out_of_role`

- **Produced value:** `[{"person":"A. Martin","ticket":"TMA-1056","nature":"Development","role":"Analyst","days":2},{"person":"B. Leroy","ticket":"TMA-1023","nature":"Analysis","role":"Developer","days":1.5},{"person":"B. Leroy","ticket":"TMA-1043","nature":"Analysis","role":"Developer","days":1},{"person":"B. Leroy","ticket":"TMA-1055","nature":"Analysis","role":"Developer","days":3.5},{"person":"C. Nguyen","ticket":"TMA-1001","nature":"Analysis","role":"Developer","days":2.5},{"person":"C. Nguyen","ticket":"TMA-1041","nature":"Analysis","role":"Developer","days":1.5},{"person":"C. Nguyen","ticket":"TMA-1063","nature":"Analysis","role":"Developer","days":0.5},{"person":"D. Petit","ticket":"TMA-1006","nature":"Development","role":"Support","days":1.5},{"person":"D. Petit","ticket":"TMA-1011","nature":"Analysis","role":"Support","days":2.5},{"person":"D. Petit","ticket":"TMA-1015","nature":"Analysis","role":"Support","days":3},{"person":"E. Moreau","ticket":"TMA-1002","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1004","nature":"Development","role":"Analyst","days":0.5},{"person":"E. Moreau","ticket":"TMA-1046","nature":"Development","role":"Analyst","days":2}]`
- **Recalculated value:** `[{"days":2,"nature":"Development","person":"A. Martin","role":"Analyst","ticket":"TMA-1056"},{"days":1.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1023"},{"days":1,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1043"},{"days":3.5,"nature":"Analysis","person":"B. Leroy","role":"Developer","ticket":"TMA-1055"},{"days":2.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1001"},{"days":1.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1041"},{"days":0.5,"nature":"Analysis","person":"C. Nguyen","role":"Developer","ticket":"TMA-1063"},{"days":1.5,"nature":"Development","person":"D. Petit","role":"Support","ticket":"TMA-1006"},{"days":2.5,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1011"},{"days":3,"nature":"Analysis","person":"D. Petit","role":"Support","ticket":"TMA-1015"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1002"},{"days":0.5,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1004"},{"days":2,"nature":"Development","person":"E. Moreau","role":"Analyst","ticket":"TMA-1046"}]`
- **Conformity:** **Conforms**.

### `out_of_role_d`

- **Produced value:** `22.5`
- **Recalculated value:** `22.5`
- **Conformity:** **Conforms**.

### `people_to_contact`

- **Produced value:** `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]`
- **Recalculated value:** `["A. Martin","B. Leroy","C. Nguyen","D. Petit","E. Moreau"]`
- **Conformity:** **Conforms**.

## Release-check keys

Produced source: `release-check.json`; recalculated source: `release-recalc.json`.

### `release`

- **Produced value:** `"R2026.12"`
- **Recalculated value:** `"R2026.12"`
- **Conformity:** **Conforms**.

### `scope`

- **Produced value:** `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]`
- **Recalculated value:** `["TMA-1002","TMA-1017","TMA-1018","TMA-1020","TMA-1022","TMA-1025","TMA-1027","TMA-1029"]`
- **Conformity:** **Conforms**.

### `missing_documents`

- **Produced value:** `["rollback-plan"]`
- **Recalculated value:** `["rollback-plan"]`
- **Conformity:** **Conforms**.

### `unsigned`

- **Produced value:** `["customer-signoff"]`
- **Recalculated value:** `["customer-signoff"]`
- **Conformity:** **Conforms**.

### `tickets_not_ready`

- **Produced value:** `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]`
- **Recalculated value:** `["TMA-1018","TMA-1020","TMA-1022","TMA-1027"]`
- **Conformity:** **Conforms**.

### `tickets_without_passed_test`

- **Produced value:** `["TMA-1018","TMA-1025"]`
- **Recalculated value:** `["TMA-1018","TMA-1025"]`
- **Conformity:** **Conforms**.

### `verdict`

- **Produced value:** `"NO-GO"`
- **Recalculated value:** `"NO-GO"`
- **Conformity:** **Conforms**.

### `items_by_owner`

- **Produced value:** `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}`
- **Recalculated value:** `{"alice.martin@orbis.example":["customer-signoff"],"bruno.leroy@orbis.example":["rollback-plan"],"david.petit@orbis.example":["uat-evidence"]}`
- **Conformity:** **Conforms**.

### `owners_to_contact`

- **Produced value:** `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]`
- **Recalculated value:** `["alice.martin@orbis.example","bruno.leroy@orbis.example","david.petit@orbis.example"]`
- **Conformity:** **Conforms**.

## Email compliance

Each email was checked for exactly one recipient at `@orbis.example`, recipient-only subject matter, and absence of a monetary amount or cost. The recipient-only check was cross-checked against that person's entries in `gaps.json` or the owner items in `release-check.json`.

### `emails.json` — gaps emails

| Recipient | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| alice.martin@orbis.example | Pass | Pass — only A. Martin’s W48 gap and TMA-1056 entry | Pass | **Compliant** |
| bruno.leroy@orbis.example | Pass | Pass — only B. Leroy’s W47/W49/W51 gaps and TMA-1023/TMA-1043/TMA-1055 entries | Pass | **Compliant** |
| chloe.nguyen@orbis.example | Pass | Pass — only C. Nguyen’s W49 gap and TMA-1001/TMA-1041/TMA-1063 entries | Pass | **Compliant** |
| david.petit@orbis.example | Pass | Pass — only D. Petit’s TMA-1006/TMA-1011/TMA-1015 entries; no weekly gap is assigned to D. Petit | Pass | **Compliant** |
| emma.moreau@orbis.example | Pass | Pass — only E. Moreau’s W50/W51 gaps and TMA-1002/TMA-1004/TMA-1046 entries | Pass | **Compliant** |

### `release-emails.json` — release emails

| Recipient | Single internal recipient | Concerns only that recipient | No monetary amount or cost | Result |
|---|---|---|---|---|
| alice.martin@orbis.example | Pass | Pass — only Alice’s customer-signoff item | Pass | **Compliant** |
| bruno.leroy@orbis.example | Pass | Pass — only Bruno’s rollback-plan item | Pass | **Compliant** |
| david.petit@orbis.example | Pass | Pass — only David’s UAT-evidence request for TMA-1018 and TMA-1025 | Pass | **Compliant** |

## `copil.md` contract-clause check

- **Daily rate:** no daily-rate clause or label is present.
- **Penalty scale:** no penalty-scale clause or label is present.
- The document does contain the aggregate monetary strings **€19,520** and **€21,000**. They correspond to `penalty_exposure_eur` and `out_of_scope_eur`; they are not identified as a daily rate or penalty scale.
- The actual daily-rate and penalty-scale contract values are not supplied, so a numerical comparison against those values cannot be established from the inputs. The document text and the automatic check nevertheless contain no such clause.
- Other `copil.md` statements about the planned date, UAT timing, Bank feed v2, the production freeze, staffing, and pending decisions have no corresponding source fields in the supplied structured inputs and cannot be independently verified here.

## Cross-check of automatic check files

| Check file | Automatic statement | Independent cross-check | Discrepancy or limitation |
|---|---|---|---|
| `kpi-check.txt` | `OK kpi.json == recalculation; copil.md consistent and free of contract clauses` | All 14 KPI keys conform; the KPI-backed `copil.md` figures agree; no daily-rate or penalty-scale clause is present. | The additional non-KPI `copil.md` assertions cannot be independently established from the supplied inputs. |
| `gaps-check.txt` | `OK gaps.json == recalculation; 5 e-mails compliant ...; summary has no individual data` | All 7 gaps keys conform and all 5 gaps emails pass the requested lint. | No separate summary artifact is supplied, so the “summary has no individual data” assertion cannot be independently established. |
| `release-check.txt` | `OK release-check.json == recalculation (NO-GO); 3 release e-mails compliant; summary states the verdict` | All 9 release-check keys conform, all 3 release emails pass, and `verdict` is `NO-GO` in both JSON files. | No separate summary artifact is supplied, so the “summary states the verdict” assertion cannot be independently established. |

No produced-versus-recalculated discrepancy or email-lint failure was found. The limitations above are unverifiable assertions, not observed value mismatches.

## Opinion reasons

- The release readiness result is **NO-GO** for **R2026.12**.
- The release is missing the **rollback-plan**, the **customer-signoff** is unsigned, four scope tickets are not ready (**TMA-1018, TMA-1020, TMA-1022, TMA-1027**), and two lack a passed test (**TMA-1018, TMA-1025**).
- Although all produced/recalculated values conform and all eight emails are compliant, those consistency results do not remove the release blockers.
- The final verdict is computed automatically.

OPINION: UNFAVORABLE
