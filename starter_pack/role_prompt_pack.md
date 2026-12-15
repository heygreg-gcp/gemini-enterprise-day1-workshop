# Role-based prompt swap pack (synthetic training scenarios)

**Audience:** Workshop attendees and facilitators tailoring Day 1 labs to Finance, Sales, Human Resources, Legal, or IT Operations  
**Synthetic data notice:** Every scenario, metric, name, and `@example.com` email address in this guide is 100% synthetic training data for **Cymbal Retail**. Never paste confidential production records, customer personal data, or credentials into pilot prompts.  
**Last updated:** December 15, 2026

Use this companion pack when attendees want to practice Labs 2, 3, and 5 with scenarios matching their department rather than the default retail sales scenario. Every swap works across **Track A (Google Workspace)**, **Track B (Microsoft 365)**, and the **Zero-Connector Fallback** track.

## How to apply a role swap during Day 1

Follow these four quick steps to substitute your department scenario without slowing the room:

1. **Keep Labs 0, 1, 4, 6, and 7 identical:** The setup, Memory, Scheduled Task, Project, and cleanup steps remain the same for every function.
2. **Attach the Excel workbook or paste the table:** Attach the matching `.xlsx` workbook from `starter_pack/role_workbooks/` via **+ > Upload files** (if local uploads are restricted by browser policy, copy and paste the Markdown table below directly under your prompt on **ALL tracks**: Google Workspace, Microsoft 365, and Fallback).
3. **Swap prompts in Lab 2 and Lab 3:** Run the **Lab 2 prompt** below (which creates a draft document and an unsent email draft, matching Lab 2 Steps 3 and 5), then stay in the same conversation and run the **Lab 3 Skill extraction prompt**.
4. **Swap the two-phase Skill in Lab 5:** Run the **Lab 5 Skill creation prompt**, save the Skill, test **Not now** (or **Deny**), refine as listed in the checkpoint, verify the updated exact math, and select **Allow** (or **Allow once**)—**never select Always allow**.

## Role Swap 1: Finance and commercial planning

Use this swap for Financial Planning and Analysis, procurement, or controller teams focused on budget variance and quarterly close readiness.

**Downloadable Excel workbook:** [`finance_cost_center_variance.xlsx`](role_workbooks/finance_cost_center_variance.xlsx) (upload via **+ > Upload files**, or paste the table below directly under your prompt on ALL tracks if local uploads are restricted):

| Cost center | Department | Q4 budget (USD) | Q4 actual (USD) | Owner | Owner email |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CC-104 | Cloud Infrastructure | \$240,000 | \$278,400 | Morgan Patel | `morgan-patel@example.com` |
| CC-211 | Regional Freight | \$185,000 | \$212,750 | Jordan Taylor | `jordan-taylor@example.com` |
| CC-309 | Store Equipment | \$310,000 | \$294,500 | Alex Rivera | `alex-rivera@example.com` |
| CC-418 | Marketing Events | \$150,000 | \$147,000 | Sam Chen | `sam-chen@example.com` |
| CC-522 | Vendor Licensing | \$195,000 | \$224,250 | Casey Morgan | `casey-morgan@example.com` |

* **Lab 2 prompt (Executive close readiness brief):**
  `Prepare a Q4 cost-center variance brief for tomorrow's finance leadership review using the synthetic table pasted below (plus any relevant non-sensitive notes in my connected email or files). Apply my saved report preferences, lead with a summary table showing Cost Center, Budget, Actual, Dollar Variance, and Percentage Variance, bold any cost center exceeding budget by more than 10.00%, list three mitigation actions, save the briefing as a new Google Doc or downloadable Word (.docx) file named "Executive Briefing - Draft," and prepare an unsent email draft in Gmail or Outlook (or an UNSENT DRAFT block in chat if no email connector is enabled) to my manager. Do not send the email.` *(If an approval card appears, select **Allow** or **Allow once**, never **Always allow**.)*
* **Lab 3 Skill extraction prompt (`q4-budget-variance-brief`):**
  `Turn the workflow we just completed into a reusable skill named "q4-budget-variance-brief". It should accept a pasted or attached cost-center variance table, apply my saved formatting rules, bold any cost center over budget by more than 10.00%, generate a briefing document with an Open Questions section, and prepare an unsent email draft without ever sending automatically.`
* **Lab 5 Skill creation prompt (`finance-variance-action-check`):**
  `Create a reusable skill named "finance-variance-action-check". Phase 1: Read the provided cost-center budget table, run exact decimal calculations (never estimate in prose) for dollar overrun and percentage overrun, flag every cost center more than 10.00% over budget, output a summary table with exact total overrun, and build a formatted spreadsheet plus an interactive HTML KPI dashboard. Phase 2: Stop and ask for my explicit approval showing the total overrun and affected owner emails before creating any unsent email draft (or downloadable .eml draft block if no email connector is active). Never send automatically.`
* **Lab 5 verification checkpoint:** Paste the table above and run `/finance-variance-action-check`. Confirm exact totals: three cost centers exceed budget (`CC-104` at `+$38,400.00` or `+16.00%`, `CC-211` at `+$27,750.00` or `+15.00%`, and `CC-522` at `+$29,250.00` or `+15.00%`) for a combined overrun of `+$95,400.00`. Select **Not now** (or **Deny**) on Phase 2, instruct Gemini to exclude `CC-522`, and confirm the revised overrun drops to `+$66,150.00` (addressed to `morgan-patel@example.com` and `jordan-taylor@example.com`) before selecting **Allow** (or **Allow once**).

## Role Swap 2: Sales and account management

Use this swap for account executives, customer success managers, and commercial operations teams preparing renewal or quarterly business reviews (QBRs).

**Downloadable Excel workbook:** [`sales_renewal_risk.xlsx`](role_workbooks/sales_renewal_risk.xlsx) (upload via **+ > Upload files**, or paste the table below directly under your prompt on ALL tracks if local uploads are restricted):

| Account name | Segment | Annual contract (USD) | Usage target (%) | Usage actual (%) | Days to renewal | Owner email |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Northwind Foods | Enterprise | \$420,000 | 85 | 68 | 28 | `northwind-ae@example.com` |
| Contoso Logistics | Enterprise | \$315,000 | 80 | 84 | 45 | `contoso-ae@example.com` |
| Fabrikam Stores | MidMarket | \$165,000 | 75 | 61 | 19 | `fabrikam-ae@example.com` |
| Tailspin Goods | Enterprise | \$290,000 | 80 | 79 | 60 | `tailspin-ae@example.com` |
| BlueYonder Supply | MidMarket | \$140,000 | 75 | 58 | 24 | `blueyonder-ae@example.com` |

* **Lab 2 prompt (Renewal risk briefing):**
  `Prepare an executive renewal risk briefing using the synthetic account table pasted below (plus any relevant non-sensitive context from my connected calendar, email, or files). Apply my saved report preferences, rank accounts renewing within 30 days first, bold any account trailing its usage target by more than 10 percentage points, propose three executive outreach actions, save the briefing as a new Google Doc or downloadable Word (.docx) file named "Executive Briefing - Draft," and prepare an unsent email draft in Gmail or Outlook (or an UNSENT DRAFT block in chat if no email connector is enabled) to my manager. Do not send the email.` *(If an approval card appears, select **Allow** or **Allow once**, never **Always allow**.)*
* **Lab 3 Skill extraction prompt (`renewal-risk-briefing`):**
  `Turn the workflow we just completed into a reusable skill named "renewal-risk-briefing". It should evaluate a pasted or attached account renewal table, rank renewals within 30 days first, bold usage shortfalls greater than 10 percentage points, generate a structured briefing document with an Open Questions section, and prepare an unsent summary email draft without ever sending automatically.`
* **Lab 5 Skill creation prompt (`renewal-action-check`):**
  `Create a reusable skill named "renewal-action-check". Phase 1: Read the provided renewal table, run exact decimal calculations (never estimate in prose) to compute usage gaps and total annual contract value renewing within 30 days with usage trailing target by more than 10 percentage points, output a summary table, and build a formatted spreadsheet plus an interactive HTML KPI dashboard. Phase 2: Stop and ask for my explicit approval showing the total at-risk contract value and affected owner emails before creating any unsent email draft (or downloadable .eml draft block if no email connector is active). Never send automatically.`
* **Lab 5 verification checkpoint:** Paste the table above and run `/renewal-action-check`. Confirm exact at-risk contract value renewing within 30 days (`Northwind Foods` `$420,000.00`, `Fabrikam Stores` `$165,000.00`, and `BlueYonder Supply` `$140,000.00`, totaling `$725,000.00` across three accounts). Select **Not now** (or **Deny**) on Phase 2, narrow to Enterprise accounts only, and confirm the revised figure updates to `$420,000.00` (addressed to `northwind-ae@example.com`) before selecting **Allow** (or **Allow once**).

## Role Swap 3: Human resources and people operations

Use this swap for recruiting leads, human resources business partners, and learning teams tracking hiring pipelines and onboarding readiness.

**Downloadable Excel workbook:** [`hr_hiring_velocity.xlsx`](role_workbooks/hr_hiring_velocity.xlsx) (upload via **+ > Upload files**, or paste the table below directly under your prompt on ALL tracks if local uploads are restricted):

| Department | Open roles | Target days to fill | Actual days to fill | Recruiter lead | Owner email |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Supply Chain Ops | 12 | 45 | 58 | Jordan Taylor | `jordan-taylor@example.com` |
| Retail Analytics | 8 | 50 | 47 | Alex Rivera | `alex-rivera@example.com` |
| Store Leadership | 15 | 35 | 44 | Sam Chen | `sam-chen@example.com` |
| Corporate Finance | 5 | 40 | 39 | Morgan Patel | `morgan-patel@example.com` |
| IT Service Desk | 10 | 30 | 37 | Casey Morgan | `casey-morgan@example.com` |

* **Lab 2 prompt (Hiring velocity review):**
  `Build a concise hiring pipeline brief for our weekly people leadership meeting using the synthetic recruiting table pasted below (plus any relevant non-sensitive context from my connected workspace). Apply my saved report preferences, lead with a summary table showing Department, Open Roles, Target Days, Actual Days, and Percentage Slip, bold any department exceeding target days to fill by more than 10.00%, suggest three recruiting bottlenecks to review, save the briefing as a new Google Doc or downloadable Word (.docx) file named "Executive Briefing - Draft," and prepare an unsent email draft in Gmail or Outlook (or an UNSENT DRAFT block in chat if no email connector is enabled) to my manager. Do not send the email.` *(If an approval card appears, select **Allow** or **Allow once**, never **Always allow**.)*
* **Lab 3 Skill extraction prompt (`hiring-velocity-review`):**
  `Turn the workflow we just completed into a reusable skill named "hiring-velocity-review". It should evaluate a pasted or attached recruiting velocity table, calculate exact percentage slip over target days to fill, bold slips above 10.00%, generate a structured briefing document with an Open Questions section, and prepare an unsent summary email draft without ever sending automatically.`
* **Lab 5 Skill creation prompt (`hiring-slip-action-check`):**
  `Create a reusable skill named "hiring-slip-action-check". Phase 1: Read the provided recruiting table, run exact decimal calculations (never estimate in prose) to compute total open roles, percentage slip per department, and total flagged open roles exceeding 10.00% slip, output a summary table, and build a formatted spreadsheet plus an interactive HTML KPI dashboard. Phase 2: Stop and ask for my explicit approval showing the flagged role count and affected recruiter emails before creating any unsent email draft (or downloadable .eml draft block if no email connector is active). Never send automatically.`
* **Lab 5 verification checkpoint:** Paste the table above and run `/hiring-slip-action-check`. Confirm exact counts: `50` total open roles across five departments, with three departments slipping past 10.00% (`Supply Chain Ops` at `+28.89%`, `Store Leadership` at `+25.71%`, and `IT Service Desk` at `+23.33%`, representing `37` of `50` open roles or `74.00%`). Select **Not now** (or **Deny**) on Phase 2, filter out `IT Service Desk`, and verify the flagged count drops to `27` open roles (addressed to `jordan-taylor@example.com` and `sam-chen@example.com`) before selecting **Allow** (or **Allow once**).

## Role Swap 4: Legal and vendor compliance

Use this swap for commercial counsel, procurement compliance, and privacy teams reviewing standard vendor contract clauses against an internal playbook.

**Downloadable Excel workbook:** [`legal_vendor_compliance.xlsx`](role_workbooks/legal_vendor_compliance.xlsx) (upload via **+ > Upload files**, or paste the table below directly under your prompt on ALL tracks if local uploads are restricted):

| Vendor name | Contract value (USD) | Liability cap (months) | Breach notice (hours) | Data location | Owner email |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Apex Analytics | \$220,000 | 12 | 24 | United States | `apex-counsel@example.com` |
| Summit Cloud | \$380,000 | 6 | 72 | Global | `summit-counsel@example.com` |
| Harbor Logistics | \$145,000 | 12 | 48 | United States | `harbor-counsel@example.com` |
| Crestline Tools | \$295,000 | 3 | 96 | Global | `crestline-counsel@example.com` |
| Meridian Data | \$180,000 | 12 | 24 | European Union | `meridian-counsel@example.com` |

* **Lab 2 prompt (Vendor clause redline triage):**
  `Review the synthetic vendor contract table pasted below against our standard policy baseline (minimum 12-month liability cap and maximum 48-hour breach notice). Apply my saved report preferences, lead with a compact compliance table flagging every exception in bold, summarize the top three negotiation priorities for counsel review, save the memo as a new Google Doc or downloadable Word (.docx) file named "Executive Briefing - Draft," and prepare an unsent email draft in Gmail or Outlook (or an UNSENT DRAFT block in chat if no email connector is enabled) to my manager. Do not send the email.` *(If an approval card appears, select **Allow** or **Allow once**, never **Always allow**.)*
* **Lab 3 Skill extraction prompt (`vendor-clause-triage`):**
  `Turn the workflow we just completed into a reusable skill named "vendor-clause-triage". It should audit a pasted or attached vendor contract summary against our minimum 12-month liability cap and maximum 48-hour breach notice baseline, flag every non-compliant clause in bold, generate a counsel briefing document with an Open Questions section, and prepare an unsent summary email draft without ever sending automatically.`
* **Lab 5 Skill creation prompt (`vendor-risk-action-check`):**
  `Create a reusable skill named "vendor-risk-action-check". Phase 1: Read the provided vendor contract table, run exact decimal calculations (never estimate in prose) to compute total contract pool value, total non-compliant contract value breaching both policy standards, and percentage of pool exposed, output a summary table, and build a formatted spreadsheet plus an interactive HTML KPI dashboard. Phase 2: Stop and ask for my explicit approval showing the exposed contract total and affected counsel owner emails before creating any unsent email draft (or downloadable .eml draft block if no email connector is active). Never send automatically.`
* **Lab 5 verification checkpoint:** Paste the table above and run `/vendor-risk-action-check`. Confirm exact totals: two contracts breach both standards (`Summit Cloud` at `$380,000.00` with 6-month cap and 72-hour notice, and `Crestline Tools` at `$295,000.00` with 3-month cap and 96-hour notice), totaling `$675,000.00` (`55.33%` of the `$1,220,000.00` total contract pool). Select **Not now** (or **Deny**) on Phase 2, restrict outreach to contracts above `$300,000.00` only (`Summit Cloud`, addressed to `summit-counsel@example.com`), and approve the revised draft with **Allow** (or **Allow once**).

## Role Swap 5: IT operations and service management

Use this swap for IT service desk leads, site reliability teams, and enterprise application administrators tracking incident Service Level Agreement (SLA) compliance.

**Downloadable Excel workbook:** [`it_ops_sla_incidents.xlsx`](role_workbooks/it_ops_sla_incidents.xlsx) (upload via **+ > Upload files**, or paste the table below directly under your prompt on ALL tracks if local uploads are restricted):

| Ticket ID | Priority | SLA limit (hours) | Elapsed (hours) | Service owner | Owner email |
| :--- | :--- | :--- | :--- | :--- | :--- |
| INC-4012 | Priority 1 | 4 | 3.5 | Jordan Taylor | `jordan-taylor@example.com` |
| INC-4019 | Priority 2 | 8 | 6.5 | Alex Rivera | `alex-rivera@example.com` |
| INC-4024 | Priority 2 | 8 | 4.0 | Sam Chen | `sam-chen@example.com` |
| INC-4031 | Priority 1 | 4 | 2.0 | Morgan Patel | `morgan-patel@example.com` |
| INC-4038 | Priority 3 | 24 | 19.5 | Casey Morgan | `casey-morgan@example.com` |

* **Lab 2 prompt (Shift handoff escalation brief):**
  `Compile an IT shift handoff brief using the synthetic incident table pasted below (plus any relevant non-sensitive context from my connected workspace). Apply my saved report preferences, calculate exact elapsed SLA percentage (Elapsed Hours divided by SLA Limit Hours times 100) for every open ticket, bold any ticket at or above 75.00% SLA burn, list three immediate handoff priorities, save the report as a new Google Doc or downloadable Word (.docx) file named "Executive Briefing - Draft," and prepare an unsent email draft in Gmail or Outlook (or an UNSENT DRAFT block in chat if no email connector is enabled) to my manager. Do not send the email.` *(If an approval card appears, select **Allow** or **Allow once**, never **Always allow**.)*
* **Lab 3 Skill extraction prompt (`it-shift-handoff-brief`):**
  `Turn the workflow we just completed into a reusable skill named "it-shift-handoff-brief". It should evaluate a pasted or attached open-ticket table, compute exact elapsed SLA percentages, bold every ticket at or above 75.00% SLA burn, generate a shift handoff document with an Open Questions section, and prepare an unsent summary email draft without ever sending automatically.`
* **Lab 5 Skill creation prompt (`sla-escalation-action-check`):**
  `Create a reusable skill named "sla-escalation-action-check". Phase 1: Read the provided open-ticket table, run exact decimal calculations (never estimate in prose) to compute elapsed SLA percentage for every ticket, flag every ticket at or above 75.00% burn, output a summary table, and build a formatted spreadsheet plus an interactive HTML KPI dashboard. Phase 2: Stop and ask for my explicit approval showing the flagged ticket IDs and service owner emails before creating any unsent email draft (or downloadable .eml draft block if no email connector is active). Never send automatically.`
* **Lab 5 verification checkpoint:** Paste the table above and run `/sla-escalation-action-check`. Confirm exact percentages: three tickets reach or exceed 75.00% burn (`INC-4012` at `87.50%`, `INC-4019` at `81.25%`, and `INC-4038` at `81.25%`), while `INC-4024` (`50.00%`) and `INC-4031` (`50.00%`) remain healthy. Select **Not now** (or **Deny**) on Phase 2, restrict escalation to Priority 1 and Priority 2 tickets only (`INC-4012` and `INC-4019`, addressed to `jordan-taylor@example.com` and `alex-rivera@example.com`), and approve the revised unsent draft with **Allow** (or **Allow once**).
