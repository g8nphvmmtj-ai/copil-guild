# Orbis maintenance — steering-committee brief

**Reporting date: 18 December 2026**

## Known facts

- **Volume:** 80 tickets — 15 Open, 20 In progress, 7 In UAT and 38 Resolved. There are 42 open tickets: 2 P1, 6 P2, 24 P3 and 10 P4.
- **Open P1s:** **TMA-1008** (In progress; due 19 December) and **TMA-1074** (In progress; due 28 November). TMA-1074 is already beyond SLA at the reporting date.
- **SLA:** 30 open tickets have a due date before the reporting date: TMA-1003, TMA-1007, TMA-1012, TMA-1014, TMA-1015, TMA-1018, TMA-1023, TMA-1026, TMA-1028, TMA-1033, TMA-1035, TMA-1037, TMA-1039, TMA-1042, TMA-1044, TMA-1046, TMA-1047, TMA-1048, TMA-1049, TMA-1050, TMA-1051, TMA-1056, TMA-1057, TMA-1058, TMA-1060, TMA-1066, TMA-1072, TMA-1074, TMA-1077 and TMA-1080. **Aggregated penalty exposure: €19,520**; this is an estimate, not a confirmed charge.
- **Effort:** estimated **145.5 days**, spent **167 days**, booked **111 days**. Spent effort is 21.5 days above estimate; booked effort is 56 days below spent effort, so the two effort records need reconciliation.
- **Out-of-scope effort:** **21 days / €21,000** (aggregated), from time entries on TMA-1002, TMA-1010, TMA-1011, TMA-1016, TMA-1020, TMA-1021, TMA-1027, TMA-1040, TMA-1046, TMA-1053, TMA-1055, TMA-1056, TMA-1065, TMA-1067, TMA-1073 and TMA-1077.
- **Largest overruns (spent minus estimate):** TMA-1010, TMA-1033 and TMA-1047, each **2 days** (4.5 days spent versus 2.5 estimated).
- **Milestone:** **December release go-live** is **At risk**, planned for 19 December. The December fix batch reached UAT late, on 15 December against an 11 December plan. Bank feed v2 cutover is recorded as On track for 15 January.

## Decisions pending and uncertainties

- No decision has yet been taken on whether to prioritise **bank feed v2** or the **Sales changes**; customer arbitration is expected.
- A request for **one extra person in January** has not been decided.
- The production freeze starts on **21 December**. If the December release is not delivered before then, it is expected to slip to January; the actual outcome is not yet known.
- E. Moreau is half-time on the project until the end of January. The combined effect of reduced capacity, open P1/P2 work and unresolved prioritisation may increase further SLA and schedule risk.


# COPIL time audit summary

**5 people** are concerned by at least one weekly gap or out-of-role entry.

- **Total gap:** -15.5 days (billing tool minus ticket tool).
- **Absolute gap:** 15.5 days.
- **Aggregated valued gap:** -9,595 euros.
- **Out-of-role time:** 22.5 days.

All project codes and weeks present in either tool are included. The identified entries should be corrected before 2026-12-23.


# Release R2026.12 summary

**Verdict: NO-GO.**

- Missing document: `rollback-plan` (`rollback-plan.md`).
- Customer sign-off is unsigned (`Status: PENDING`).
- Tickets not ready: TMA-1018, TMA-1020, TMA-1022, TMA-1027.
- Tickets without passed UAT tests: TMA-1018, TMA-1025.
