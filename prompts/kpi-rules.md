# KPI rules

Use 2026-12-18 as the reporting date. Write `/sandbox/out/kpi.json` with exactly the keys below. Round numbers to 2 decimals and sort ID lists ascending. Treat date differences as whole calendar days.

- `tickets_total`: number of tickets.
- `by_status`: counts with exactly `Open`, `In progress`, `In UAT`, `Resolved`.
- `open_by_priority`: counts for `P1`, `P2`, `P3`, `P4` among open tickets (status other than `Resolved`).
- `open_p1`: keys of open P1 tickets.
- `sla_breaches`: keys of open tickets with `sla_due` before 2026-12-18.
- `penalty_exposure_eur`: for each breached P1 or P2 ticket, multiply days from `sla_due` to 2026-12-18 by the corresponding daily penalty in the contract; sum.
- `effort_estimated_d`: sum of all ticket `estimate_d`.
- `effort_spent_d`: sum of all ticket `spent_d`.
- `effort_booked_d`: sum of `days` in the normalized `time` list.
- `out_of_scope_tickets`: keys of tickets whose type is `Change` and whose module is listed as out of scope in the contract.
- `out_of_scope_d`: sum of time-entry days on those tickets.
- `out_of_scope_eur`: `out_of_scope_d` multiplied by the contract daily rate.
- `top3_overruns`: up to three objects with exactly `key` and `overrun_d`, ranked by `spent_d − estimate_d` descending, then key ascending.
- `milestone_at_risk`: name of the milestone with status `At risk`.
