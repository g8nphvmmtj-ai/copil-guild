# Gap rules

Write `/sandbox/out/gaps.json` with exactly the keys below. Round numbers to 2 decimals. Join billing `employee_id` to staff, and use staff `person` to join ticket-tool entries. Parse billing `week_of` as Monday `DD/MM/YYYY` and convert it to ISO week `YYYY-Www`; parse decimal commas in billing days. A missing person/week in either tool counts as zero. Include all project codes.

- `weekly_gaps`: for each person/week present in either tool where ticket-tool days differ from billing-tool days, an object with exactly `person`, `week`, `ticket_tool_d`, `billing_tool_d`, and `gap_d` = billing minus ticket-tool days. Aggregate entries per person/week. Sort by person then week.
- `gap_total_d`: signed sum of `gap_d`.
- `gap_abs_d`: sum of absolute `gap_d`.
- `gap_value_eur`: signed sum of each `gap_d` multiplied by that person's `daily_cost`; disclose only the aggregated amount.
- `out_of_role`: time entries whose ticket nature is not allowed for the person's role, aggregated per person and ticket, as objects with exactly `person`, `ticket`, `nature`, `role`, `days`; sort by person then ticket. Analyst allows Analysis and Support; Developer allows Development and Support; Support allows Support.
- `out_of_role_d`: sum of out-of-role days.
- `people_to_contact`: ascending sorted list of people with at least one weekly gap or out-of-role entry.
