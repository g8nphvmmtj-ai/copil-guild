# Orbis maintenance — steering committee brief

**Reporting date: 18 December 2026**

## Position and volumes

The normalized data contains **80 tickets**: 24 Changes, 42 Incidents and 14 Requests. **38 are resolved** and **42 remain open**: 15 Open, 20 In progress and 7 In UAT. Open priorities are **P1: 2, P2: 6, P3: 24, P4: 10**.

## Delivery, SLA and effort

- **Open P1s:** TMA-1008 (In progress; due 19 December) and TMA-1074 (In progress; due 28 November and breached).
- **SLA breaches:** **30 of the 42 open tickets** have a due date before the reporting date. The **aggregate penalty exposure is €19,520**; this is calculated exposure, not confirmation that penalties have been invoiced.
- **Effort:** **145.5 days estimated**, **167.0 days spent on tickets**, and **111.0 days booked in normalized time entries**. Spent effort exceeds estimate by **21.5 days**. Booked effort is **56.0 days below** ticket-reported spent effort; the supplied data does not explain that difference.
- **Out-of-scope effort:** **21.0 days / €21,000** in aggregate across **TMA-1002, TMA-1010, TMA-1011, TMA-1016, TMA-1020, TMA-1021, TMA-1027, TMA-1040, TMA-1046, TMA-1053, TMA-1055, TMA-1056, TMA-1065, TMA-1067, TMA-1073 and TMA-1077**.
- **Top three overruns** (spent minus estimate): **TMA-1010 +2.0 days, TMA-1033 +2.0 days, TMA-1047 +2.0 days**. Each has 4.5 days spent against a 2.5-day estimate.

## Milestone, decisions and risks

**Known:** the **December release go-live** (planned 19 December) is **At risk**. The production freeze starts on 21 December; if the release is not delivered before then, it slips to January. The December fix batch in UAT was reached late (15 December against an 11 December plan). Bank feed v2 cutover is On track for 15 January 2027.

**Decisions not yet taken:** whether to prioritise bank feed v2 or the Sales changes (customer arbitration is expected), and whether to add the requested extra person for January.

**Risks and uncertainty:** immediate recovery of the two open P1s and the 30 overdue open tickets is needed. E. Moreau is half-time through the end of January, adding capacity risk while the January staffing decision is pending. The effort discrepancy and 21.0 days of out-of-scope work reduce forecast confidence. The inputs do not establish whether penalties have been incurred, whether the out-of-scope work is billable, or whether the release will actually slip; those remain matters for confirmation or decision.


# COPIL time audit summary

The audit covers **5 people** with discrepancies requiring follow-up.

- **Total gap:** -15.5 days
- **Absolute gap:** 15.5 days
- **Aggregated valued gap:** -9595 euros
- **Out-of-role time:** 22.5 days

The figures compare ticket-tool and billing-tool time and identify entries outside the permitted roles. No individual details are included.


# COPIL release summary

**Release R2026.12: NO-GO.**

- Missing document: rollback-plan.
- Customer sign-off is not signed.
- Tickets not ready: TMA-1018, TMA-1020, TMA-1022, TMA-1027.
- UAT evidence: no passed test is recorded for TMA-1018; TMA-1025 is FAILED.
