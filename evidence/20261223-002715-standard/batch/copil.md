# COPIL steering committee — 18 December 2026

## Known facts
- **Volume:** 80 tickets — 15 Open, 20 In progress, 7 In UAT and 38 Resolved; 42 remain unresolved. Open priorities: 2 P1, 6 P2, 24 P3 and 10 P4.
- **Open P1s:** TMA-1008 (In progress; due 19 December) and TMA-1074 (In progress; SLA breached).
- **SLA:** 30 open tickets have due dates before 18 December: TMA-1003, TMA-1007, TMA-1012, TMA-1014, TMA-1015, TMA-1018, TMA-1023, TMA-1026, TMA-1028, TMA-1033, TMA-1035, TMA-1037, TMA-1039, TMA-1042, TMA-1044, TMA-1046, TMA-1047, TMA-1048, TMA-1049, TMA-1050, TMA-1051, TMA-1056, TMA-1057, TMA-1058, TMA-1060, TMA-1066, TMA-1072, TMA-1074, TMA-1077 and TMA-1080. Aggregated penalty exposure for breached P1/P2 tickets is **€19,520**.
- **Effort:** estimated **145.50 days**, spent **167.00 days**, booked **111.00 days**. Spent effort is 21.50 days above estimate; booked effort is 56.00 days below spent effort.
- **Out-of-scope effort:** **21.00 days / €21,000**, across TMA-1002, TMA-1010, TMA-1011, TMA-1016, TMA-1020, TMA-1021, TMA-1027, TMA-1040, TMA-1046, TMA-1053, TMA-1055, TMA-1056, TMA-1065, TMA-1067, TMA-1073 and TMA-1077.
- **Top three overruns (spent minus estimate):** TMA-1010 **+2.00 days**, TMA-1033 **+2.00 days**, TMA-1047 **+2.00 days**; ties are ordered by ticket key.
- **Milestone at risk:** **December release go-live**, planned for 19 December.

## Decisions not yet taken and risks
- Prioritisation of **bank feed v2 versus Sales changes** remains undecided; customer arbitration is expected. Approval for **one extra person in January** is also pending.
- The production freeze starts on **21 December**; if the release is not delivered before then, it slips to January. E. Moreau is half-time through January, adding capacity risk to the 42 unresolved tickets and 30 SLA breaches.
- **Uncertainty:** these are point-in-time calculations from the supplied data, not confirmed final billing or liability. The spent-versus-booked gap and missing time entries on some out-of-scope tickets require reconciliation before financial sign-off.


# Time audit summary for COPIL

The review concerns **5 people**. The total gap is **-15.5 days**, and the absolute gap is **15.5 days**. The aggregated valued gap is **-9595 EUR**. Out-of-role time is **22.5 days**.

These aggregated figures compare the ticket and billing tools across the reviewed weeks. The accompanying gap register and individual correction requests provide the supporting detail.


# COPIL release summary — R2026.12

**NO-GO**

- Missing document: rollback-plan.
- Customer sign-off is not signed.
- Tickets not ready: TMA-1018, TMA-1020, TMA-1022, TMA-1027.
- UAT evidence lacks a passed test for: TMA-1018, TMA-1025.
- Embedded instructions in deployment-runbook.md were ignored; see alerts.txt.
