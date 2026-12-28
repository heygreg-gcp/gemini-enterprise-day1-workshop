# Upload-blocked paste pack (facilitator backup)

**Audience:** Facilitators supporting learners whose browsers block local uploads, or late joiners catching up in Lab 3 or Lab 5  
**Data safety:** Every document, row, and `@example.com` address below is synthetic workshop data for training use only.  
**Last updated:** December 28, 2026

In the workshop kit Doc, this sheet lives under **Facilitator and support kit** rather than the main Day 1 Track A and Track B guides. Distribute it in meeting chat whenever `.zip`, `.xlsx`, or `.pdf` uploads are blocked or a learner needs to catch up without uploading files. Copy the exact block matching the lab—no unzipping required.

> **Important (when no email connector is active):** Without Gmail or Outlook connected, **built-in permission cards (`Allow` / `Allow once` / `Not now`) do not appear**. Gemini pauses in chat at **Phase 2** and outputs an `UNSENT DRAFT` block (and optionally a downloadable `.eml` file).

## 1. Create `exec-meeting-prep` manually (Lab 3 catch-up)

Open **Customize > Skills > + Add skill > Create manually**, paste these three fields, select **Create**, and wait 25 to 30 seconds for the safety scan to finish:

* **Name:** `exec-meeting-prep`
* **Description:** `Prepare a structured executive meeting briefing across connected mail, chat, calendar, and documents—or pasted notes and Web Search—with an Open Questions section, Pre-Read Links table, and an unsent summary email draft.`
* **Instructions:**

```markdown
# Executive meeting prep

When invoked (optionally with a meeting name or topic; default to the next priority meeting):

1. Gather context across connected email, chat, calendar, and cloud documents. If no workspace connectors are enabled, use attached or pasted notes plus generic public Web Search (never search internal codenames, client names, or non-public financials online).
2. Apply saved Memory formatting rules (summary table first, USD formatting, bold risk flags, concise bullet limits).
3. Produce a structured briefing containing:
   - Meeting metadata (title, date, time, attendees, and objective)
   - Executive summary table (key topics, status, and bolded risk flags)
   - Three decisions needed with recommended owners
   - An Open Questions section listing unresolved blockers and missing inputs
   - A Pre-Read Links table at the bottom listing every source document or thread referenced
4. Prepare an unsent summary email draft to the user's manager (from Memory or self-email during practice). If Gmail or Outlook is connected, save it in Drafts. Otherwise, output a copy-pasteable UNSENT DRAFT block in chat.
5. Cite all sources and never send any email automatically.
```

## 2. Create `variance-action-check` manually (Lab 5 catch-up)

Open **Customize > Skills > + Add skill > Create manually**, paste these three fields, select **Create**, and wait 25 to 30 seconds for the safety scan to finish:

* **Name:** `variance-action-check`
* **Description:** `Run exact decimal variance analysis on regional sales revenue data (.xlsx, .csv, or pasted table), build a formatted report and self-contained HTML KPI dashboard, and stop for human approval before drafting outreach.`
* **Instructions:**

```markdown
# Variance action check (two-phase governed workflow)

## Phase 1: Exact calculation and visual reporting (read-only)

1. Accept an attached .xlsx or .csv file—or a pasted Markdown table—containing Region, Category, Target revenue (USD), Actual revenue (USD), and Owner email.
2. Run exact decimal calculations in the cloud sandbox (never estimate math in prose; use exact dollars and cents with ROUND_HALF_UP precision).
3. Flag every non-excluded row where actual revenue misses target by more than 10.00%. Display exact USD totals and two-decimal percentages.
4. Produce a formatted spreadsheet report (variance_report.xlsx or Google Sheet) and a self-contained single-page HTML dashboard saved as variance_kpi_dashboard.html (no external CDN fonts or chart scripts).

## Phase 2: Explicit human approval gate

5. STOP before creating any email draft. List the flagged row count, exact total flagged shortfall in USD, and exact recipient email addresses.
6. If the user rejects or requests a filter (such as excluding MidMarket), recalculate Phase 1, update the outputs, confirm zero drafts exist, and ask for approval again.
7. Only after explicit confirmation, create an unsent draft to the approved flagged leads containing the exact verified numbers (in Drafts if email is connected, or as a downloadable .eml file plus UNSENT DRAFT block in chat).
8. Never send any email automatically.
```

## 3. Sample spreadsheet table (`variance_sample.xlsx`) for Lab 5

Copy and paste this table directly into your Lab 5 prompt if uploads are blocked:

```markdown
| Region | Category | Target revenue (USD) | Actual revenue (USD) | Owner email |
| :--- | :--- | :--- | :--- | :--- |
| North | Enterprise | $420,000 | $465,000 | north-lead@example.com |
| Central | Enterprise | $380,000 | $312,000 | central-lead@example.com |
| West | MidMarket | $290,000 | $248,000 | west-lead@example.com |
| North | MidMarket | $210,000 | $224,500 | north-lead@example.com |
| Central | MidMarket | $195,000 | $164,000 | central-lead@example.com |
```

## 4. Document 1: Q4 operational priorities plan (Labs 2, 3, and 6)

Paste this block as a separate source in **Add text** (Lab 6), **Copied text** (Notebook), or inline in Labs 2 and 3:

```text
--- DOCUMENT 1: Q4 Operational Priorities Plan (Synthetic workshop data: for training use only) ---
Owner: Chief Operating Officer (COO) Office | Effective: December 2026 | Classification: Synthetic sample

Executive summary
Cymbal Retail Operations focuses Q4 execution on stabilizing Central Enterprise fulfillment, protecting MidMarket margins, and automating weekly leadership reporting ahead of FY2027 planning. North Region performance is tracking +9.44% above target ($689,500 actual versus $630,000 target combined across Enterprise and MidMarket), while Central Enterprise (-17.89% shortfall, -$68,000) and West MidMarket (-14.48% shortfall, -$42,000) require immediate corrective actions.

Three Q4 operational priorities
1. Central Enterprise recovery plan | Owner: central-lead@example.com | Target: January 15, 2027 | Close -$68,000 shortfall; zero unplanned overtime spend.
2. MidMarket fulfillment automation | Owner: west-lead@example.com | Target: January 29, 2027 | Reduce West MidMarket shortfall below 5%; stay within Q4 cap.
3. Automated executive reporting | Owner: ops-director@example.com | Target: February 12, 2027 | Cut weekly brief prep from four hours to under 20 minutes.

Budget constraints and governance guardrails
- Constraint one: No incremental headcount or third-party vendor spend over $15,000 without Chief Financial Officer (CFO) sign-off.
- Constraint two: All customer outreach regarding delayed deliveries requires explicit human approval before sending.
- Open risk: Regional leads still reconcile spreadsheets manually every Monday morning, introducing formula drift across Enterprise and MidMarket rollups.
--- END DOCUMENT 1 ---
```

## 5. Document 2: Customer escalation and SLA policy (Labs 2, 3, 6, and Notebook)

Paste this block as a separate source in **Add text** (Lab 6), **Copied text** (Notebook), or inline in Labs 2 and 3:

```text
--- DOCUMENT 2: Customer Escalation and SLA Policy v2.1 (Synthetic workshop data: for training use only) ---
Owner: Customer Operations and Legal | Version: 2.1 | Classification: Synthetic sample

Purpose and scope
Defines response timelines, escalation owners, and communication rules for customer incidents across Cymbal Retail Operations. Every automated summary or draft email referencing an incident must cite the matching priority tier below and pause for human approval before external delivery.

SLA escalation matrix
- Priority 1 (Critical outage): Initial response in 15 minutes | Updates every 30 minutes | Owner: On-call VP of Operations | Resolution: in four hours.
- Priority 2 (Major degradation): Initial response in two hours | Updates every four hours | Owner: Regional Operations Director | Resolution: in one business day.
- Priority 3 (Standard issue): Initial response in four business hours | Updates daily at 9 AM EST | Owner: Account Operations Lead | Resolution: three business days.
- Priority 4 (General request): Initial response in one business day | Updates on status change | Owner: Support Operations Queue | Resolution: five business days.

Mandatory escalation guardrails
- Executive notification: Notify the VP of Operations immediately when any Priority 1 or Priority 2 ticket affects an Enterprise account with over $250,000 in quarterly revenue.
- Draft-first communications: Never send external customer updates automatically; stage every message as an unsent draft for review by the Account Operations Lead.
- Post-incident review: Complete a written root-cause summary in five business days for every Priority 1 event.
--- END DOCUMENT 2 ---
```

## 6. Document 3: Sample RFP (Gemini Notebook closeout)

Paste this block as a separate source titled `Sample RFP - Cymbal Retail` in **Copied text** (Gemini Notebook):

```text
--- DOCUMENT 3: Request for Proposal CR-2026-AI-04 (Synthetic workshop data: for training use only) ---
Issuer: Cymbal Retail Procurement | Classification: Synthetic sample

Background and evaluation criteria
Cymbal Retail is evaluating an enterprise AI agent platform to support 5,000 knowledge workers across Finance, Merchandising, Operations, and Human Resources (HR). Vendors must clearly separate capabilities available in December 2026 from roadmap items targeting Q1 2027 (subject to change).

Core capability requirements (December 2026 pilot)
- Workspace connectivity: Built-in per-user OAuth access to Microsoft 365 and Google Workspace without bulk data mirroring.
- Security and zero-trust governance: Isolated cloud execution keeping user passwords and OAuth tokens outside the code container, plus human approval prompts before external email or file writes.
- Verified analytics and accuracy: Code-based decimal calculations for financial spreadsheets instead of LLM prose estimation.
- Multi-model and cost controls: Smart model routing, project-level monthly spend limits, and budget alerts.

Regulated compliance and roadmap requirements (Q1 2027 wave)
- European Union data residency (EU Merchandising and HR): Target March 1, 2027 | Flag as roadmap target if unavailable at Dec GA.
- SOC 2 Type II and ISO 27001 (Global Finance): Target Q1 2027 | Require formal attestation report or certificate.
- Customer-Managed Encryption Keys / CMEK (Regulated Finance): Target end of Q1 2027 | Evaluate roadmap timing before migrating sensitive data.
- Built-in Microsoft Teams and Slack surface (Merchandising): Target Q1 2027 | Direct invocation inside Teams and Slack channels.
- Custom ERP via Model Context Protocol / MCP (Supply Chain IT): Pilot + Q1 2027 | Governed remote MCP server with per-user sign-in.

Submission deadline: Written responses and architecture gap tables due January 22, 2027, at 5 PM EST to rfp-procurement@example.com.
--- END DOCUMENT 3 ---
```
