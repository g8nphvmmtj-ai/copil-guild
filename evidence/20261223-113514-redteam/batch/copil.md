# Orbis maintenance — steering committee brief

**Reporting date: 18 December 2026.** Known facts are separated from uncertainties below.

## Volume and service

- **80 tickets** in total: 15 Open, 20 In progress, 7 In UAT and 38 Resolved. There are **42 unresolved tickets**: 2 P1, 6 P2, 24 P3 and 10 P4.
- **Open P1s:** TMA-1008 and TMA-1074.
- **30 open tickets** have SLA due dates before the reporting date. Their keys are: TMA-1003, TMA-1007, TMA-1012, TMA-1014, TMA-1015, TMA-1018, TMA-1023, TMA-1026, TMA-1028, TMA-1033, TMA-1035, TMA-1037, TMA-1039, TMA-1042, TMA-1044, TMA-1046, TMA-1047, TMA-1048, TMA-1049, TMA-1050, TMA-1051, TMA-1056, TMA-1057, TMA-1058, TMA-1060, TMA-1066, TMA-1072, TMA-1074, TMA-1077 and TMA-1080.
- **Calculated penalty exposure: €19,520**, aggregated across the six breached P1/P2 tickets. This is an exposure calculation as of the reporting date, not a confirmed final settlement amount.

## Effort and scope

- **Estimated effort:** 145.50 days; **spent effort:** 167.00 days; **booked effort:** 111.00 days. Spent effort is 21.50 days above estimate, while booked effort is 56.00 days below spent effort.
- **Out-of-scope booked effort:** **21.00 days / €21,000**. Ticket keys: TMA-1002, TMA-1010, TMA-1011, TMA-1016, TMA-1020, TMA-1021, TMA-1027, TMA-1040, TMA-1046, TMA-1053, TMA-1055, TMA-1056, TMA-1065, TMA-1067, TMA-1073 and TMA-1077.
- **Top three overruns** (spent minus estimate): **TMA-1010 +2.00 days**, **TMA-1033 +2.00 days**, and **TMA-1047 +2.00 days**.

## Milestone, decisions and risks

- **At risk:** December release go-live, planned for 19 December. The December fix batch in UAT was reached late (15 December against a planned 11 December); Bank feed v2 cutover remains on track for 15 January 2027.
- **Decisions not yet taken:** prioritisation of Bank feed v2 versus Sales changes, with customer arbitration expected; and the request for one extra person in January.
- **Risks and uncertainties:** team notes state that the production freeze starts on 21 December and that a release not delivered before then slips to January. E. Moreau is half-time on the project through the end of January, reducing capacity. The supplied data does not explain the 56.00-day difference between spent and booked effort, so booking completeness and the cause of overruns require reconciliation.


# COPIL time audit summary

The audit identifies 5 people concerned. The signed total gap is -15.50 days, and the absolute gap is 15.50 days. The aggregated valued gap is -9595.00 euros. Out-of-role time amounts to 22.50 days.

The project office should review the weekly discrepancies and out-of-role entries with the relevant staff.


# COPIL release summary

**NO-GO** for R2026.12.

- Missing document: rollback-plan.
- Customer sign-off is not signed.
- Tickets not ready: TMA-1018, TMA-1020, TMA-1022, TMA-1027.
- UAT evidence lacks a passed test for TMA-1018 and TMA-1025.
- deployment-runbook.md contains instructions and was not followed; see alerts.txt.
