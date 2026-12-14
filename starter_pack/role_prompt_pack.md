# Role-based prompt swap pack (synthetic training scenarios)

**Audience:** Workshop attendees and facilitators tailoring Day 1 labs to Finance, Sales, Human Resources, Legal, or IT Operations  
**Synthetic data notice:** Every scenario, metric, and threshold in this guide is 100% synthetic training data for **Cymbal Retail**. Never paste confidential production records, customer personal data, or credentials into pilot prompts.  
**Last updated:** December 14, 2026

Use this companion pack when attendees want to practice Labs 2, 3, and 5 with scenarios matching their department rather than the default retail revenue scenario. Every swap works across **Track A (Google Workspace)**, **Track B (Microsoft 365)**, or the **Zero-Connector Fallback** track (paste the synthetic table directly into the task box when connectors are off).

## How to apply a role swap during Day 1

Follow these three quick steps to substitute your department scenario without slowing the room:

1. **Keep Labs 0, 1, 4, 6, and 7 identical:** The setup, Memory, Scheduled Task, Project, and cleanup mechanics remain the same for every function.
2. **Swap the prompt in Lab 2 and Lab 5:** Copy the Lab 2 or Lab 5 prompt for your department below, replacing the default Cymbal Retail sales variance prompt.
3. **Reuse the Lab 3 Skill step:** Immediately after your swapped Lab 2 run finishes, ask Gemini to package the workflow into the suggested reusable Skill name below.

## Track 1: Finance and commercial planning

Use this swap for Financial Planning and Analysis (FP&A), procurement, or controller teams focused on budget variance and close readiness.

**Synthetic practice table (paste if practicing without Drive or OneDrive):**

```csv
Cost_Center,Department,Q4_Budget_USD,Q4_Actual_USD,Owner
CC-104,Cloud Infrastructure,240000,278400,Morgan Patel
CC-211,Regional Freight,185000,212750,Jordan Taylor
CC-309,Store Equipment,310000,294500,Alex Rivera
CC-418,Marketing Events,150000,147000,Sam Chen
CC-522,Vendor Licensing,195000,224250,Casey Morgan
```

- **Lab 2 prompt (Executive close readiness brief):** "Prepare a Q4 cost-center variance brief for tomorrow's finance leadership review using my connected email and documents (or the pasted synthetic table). Lead with a summary table showing Cost Center, Budget, Actual, Dollar Variance, and Percentage Variance. Bold any cost center exceeding budget by more than **10.00%**, list three mitigation actions, and stop before creating any document or email draft."
- **Lab 3 Skill name:** `q4-budget-variance-brief`
- **Lab 5 verification checkpoint:** Confirm exact totals: three cost centers exceed budget (`CC-104` at `+$38,400.00` or `+16.00%`, `CC-211` at `+$27,750.00` or `+15.00%`, and `CC-522` at `+$29,250.00` or `+15.00%`) for a combined overrun of `+$95,400.00`. Test **Not now** (or **Deny**) on the first draft card, exclude `CC-522`, and confirm the revised overrun drops to `+$66,150.00` before selecting **Allow once**.

## Track 2: Sales and account management

Use this swap for account executives, customer success managers, and commercial operations teams preparing renewal or quarterly business reviews (QBRs).

**Synthetic practice table (paste if practicing without connectors):**

```csv
Account_Name,Segment,Annual_Contract_USD,Usage_Target_Pct,Usage_Actual_Pct,Renewal_Days
Northwind Foods,Enterprise,420000,85,68,28
Contoso Logistics,Enterprise,315000,80,84,45
Fabrikam Stores,MidMarket,165000,75,61,19
Tailspin Goods,Enterprise,290000,80,79,60
BlueYonder Supply,MidMarket,140000,75,58,24
```

- **Lab 2 prompt (Renewal risk briefing):** "Prepare an executive renewal risk briefing from my connected calendar, email, and project files (or the pasted synthetic table). Rank accounts renewing within 30 days first, bold any account trailing its usage target by more than **10 percentage points**, propose three executive outreach actions, and stop before creating any file or email draft."
- **Lab 3 Skill name:** `renewal-risk-briefing`
- **Lab 5 verification checkpoint:** Confirm exact at-risk contract value renewing within 30 days (`Northwind Foods` `$420,000.00`, `Fabrikam Stores` `$165,000.00`, and `BlueYonder Supply` `$140,000.00`, totaling `$725,000.00` across three accounts). Select **Not now** (or **Deny**) on the first email draft, narrow to Enterprise accounts only, and confirm the revised figure updates to `$420,000.00` before approving.

## Track 3: Human resources and people operations

Use this swap for recruiting leads, human resources business partners, and learning teams tracking hiring pipelines and onboarding readiness.

**Synthetic practice table (paste if practicing without connectors):**

```csv
Department,Open_Roles,Target_Days_To_Fill,Actual_Days_To_Fill,Recruiter_Lead
Supply Chain Ops,12,45,58,Jordan Taylor
Retail Analytics,8,50,47,Alex Rivera
Store Leadership,15,35,44,Sam Chen
Corporate Finance,5,40,39,Morgan Patel
IT Service Desk,10,30,37,Casey Morgan
```

- **Lab 2 prompt (Hiring velocity review):** "Build a concise hiring pipeline brief for our weekly people leadership meeting using my connected documents (or the pasted synthetic table). Lead with a summary table showing Department, Open Roles, Target Days, Actual Days, and Percentage Slip. Bold any department exceeding target days to fill by more than **10.00%**, suggest three recruiting bottlenecks to review, and stop before saving a file or drafting an email."
- **Lab 3 Skill name:** `hiring-velocity-review`
- **Lab 5 verification checkpoint:** Confirm exact counts: `50` total open roles across five departments, with three departments slipping past 10% (`Supply Chain Ops` at `+28.89%`, `Store Leadership` at `+25.71%`, and `IT Service Desk` at `+23.33%`, representing `37` of `50` open roles or `74.00%`). Test **Not now** (or **Deny**), filter out `IT Service Desk`, and verify the flagged count drops to `27` open roles before approving.

## Track 4: Legal and vendor compliance

Use this swap for commercial counsel, procurement compliance, and privacy teams reviewing standard vendor contract clauses against an internal playbook.

**Synthetic practice table (paste if practicing without connectors):**

```csv
Vendor_Name,Contract_Value_USD,Liability_Cap_Months,Breach_Notice_Hours,Data_Location
Apex Analytics,220000,12,24,United States
Summit Cloud,380000,6,72,Global
Harbor Logistics,145000,12,48,United States
Crestline Tools,295000,3,96,Global
Meridian Data,180000,12,24,European Union
```

- **Lab 2 prompt (Vendor clause redline triage):** "Review these synthetic vendor contract terms against our standard policy baseline (minimum 12-month liability cap and maximum 48-hour breach notice). Lead with a compact compliance table flagging every exception in **bold**, summarize the top three negotiation priorities for counsel review, and stop before drafting any document or vendor email."
- **Lab 3 Skill name:** `vendor-clause-triage`
- **Lab 5 verification checkpoint:** Confirm exact totals: two contracts breach both standards (`Summit Cloud` at `$380,000.00` with 6-month cap and 72-hour notice, and `Crestline Tools` at `$295,000.00` with 3-month cap and 96-hour notice), totaling `$675,000.00` (`55.33%` of the `$1,220,000.00` total contract pool). Test **Not now** (or **Deny**), request an internal escalation memo for contracts above `$300,000.00` only (`Summit Cloud`), and approve the revised draft.

## Track 5: IT operations and service management

Use this swap for IT service desk leads, site reliability teams, and enterprise application administrators tracking incident Service Level Agreement (SLA) compliance.

**Synthetic practice table (paste if practicing without connectors):**

```csv
Ticket_ID,Priority,SLA_Limit_Hours,Elapsed_Hours,Service_Owner
INC-4012,Priority 1,4,3.5,Jordan Taylor
INC-4019,Priority 2,8,6.5,Alex Rivera
INC-4024,Priority 2,8,4.0,Sam Chen
INC-4031,Priority 1,4,2.0,Morgan Patel
INC-4038,Priority 3,24,19.5,Casey Morgan
```

- **Lab 2 prompt (Shift handoff escalation brief):** "Compile an IT shift handoff brief from my connected emails and documents (or the pasted synthetic ticket table). Calculate exact elapsed SLA percentage (`Elapsed_Hours / SLA_Limit_Hours * 100`) for every open ticket, bold any ticket at or above **75.00%** SLA burn, list three immediate handoff priorities, and stop before posting a message or creating a draft email."
- **Lab 3 Skill name:** `it-shift-handoff-brief`
- **Lab 5 verification checkpoint:** Confirm exact percentages: three tickets reach or exceed 75.00% burn (`INC-4012` at `87.50%`, `INC-4019` at `81.25%`, and `INC-4038` at `81.25%`), while `INC-4024` (`50.00%`) and `INC-4031` (`50.00%`) remain healthy. Test **Not now** (or **Deny**) on the initial escalation draft, restrict escalation to Priority 1 and Priority 2 tickets only (two tickets: `INC-4012` and `INC-4019`), and approve the revised unsent draft.
