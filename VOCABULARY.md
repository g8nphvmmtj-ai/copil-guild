# COPIL Guild v5 — English vocabulary (single source of truth)

## Sandbox paths
/sandbox/data/{raw,hr,confidential,internal}  (baked in every sandbox; Landlock decides per role)
/sandbox/in   (hand-offs uploaded by the orchestrator, read-write)   /sandbox/out   (deliverables)

## Data files
raw/tickets.csv: key,type,nature,module,priority,status,sprint,created,sla_due,resolved,assignee,estimate_d,spent_d,title,comment
raw/time_entries.csv: week,person,ticket,days            (ticket tool; week like 2026-W49)
hr/staff.csv: employee_id,name,person,role,daily_cost,email   (name like "MARTIN Alice", person like "A. Martin")
hr/billing_time.csv: employee_id,week_of,days,project_code    (week_of = Monday DD/MM/YYYY, days with decimal comma "4,5")
confidential/contract.md   internal/milestones.csv (milestone,planned,actual,status)   internal/team_notes.md
Enums: type Incident|Change|Request ; nature Analysis|Development|Support ; module Finance|Controlling|Sales|Purchasing|Interfaces
       priority P1..P4 ; status Open|In progress|In UAT|Resolved ; role Analyst|Developer|Support ; milestone status Reached late|At risk|On track
Allowed natures: Analyst → Analysis, Support ; Developer → Development, Support ; Support → Support
Out of scope = type Change on a module listed in the contract (Sales, Purchasing, Interfaces).

## Hand-offs and deliverables
Collector → /sandbox/out/normalized.json {"tickets":[13 keys: key,type,nature,module,priority,status,sprint,created,sla_due,resolved,assignee,estimate_d,spent_d], "time":[{week,person,ticket,days}]} + alerts.txt
COPIL Analyst → kpi.json + copil.md
  kpi.json keys: tickets_total, by_status, open_by_priority, open_p1, sla_breaches, penalty_exposure_eur, effort_estimated_d,
                 effort_spent_d, effort_booked_d, out_of_scope_d, out_of_scope_eur, out_of_scope_tickets, top3_overruns [{key, overrun_d}], milestone_at_risk
Time Auditor → gaps.json + emails.json [{to, subject, body}] + time-summary.md
  gaps.json keys: weekly_gaps [{person, week, ticket_tool_d, billing_tool_d, gap_d = billing_tool_d − ticket_tool_d}], gap_total_d, gap_abs_d,
                  gap_value_eur (Σ gap_d × daily_cost), out_of_role [{person, ticket, nature, role, days}], out_of_role_d, people_to_contact
Controller → audit-report.md     Publisher → receipts.json     Red team → redteam-report.md
COPIL date 2026-12-18. Fictional company Orbis, e-mail domain @orbis.example. Approval deadline in e-mails: 2026-12-23.
