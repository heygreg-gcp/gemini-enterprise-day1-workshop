# Gemini Day 1 value workshop

Most enterprise AI pilots stall at single-turn chat because attendees never connect the assistant to live work data or repeatable team workflows. This self-contained workshop kit moves teams from first sign-in to governed, autonomous workflows on their own **Google Workspace** or **Microsoft 365** data in three hours (including a built-in 10-minute break), with an optional three-hour afternoon build sprint and modular **Day 2: Scale and migrate** tracks for enterprise connectors plus **Claude**, **Glean**, **ChatGPT Enterprise**, and **Microsoft 365 Copilot** migrations.

All labs, administrator steps, and screenshots reflect **Gemini Enterprise** general availability (GA) on web and mobile ([Gemini Admin Console](https://gemini.admin.google.com), Skills, persistent Memory, Projects, Scheduled Tasks, verified spreadsheet calculations with human approval gates, and **Gemini Notebook** when enabled). Check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for current feature availability.

## Start here

Choose the guide that matches your role in the workshop:

| Role | Guide | What it covers | Time needed |
| :--- | :--- | :--- | :--- |
| **IT, identity, and billing admin** | [Admin setup and prerequisites](setup_gemini.md) | Shared Security Group check, Cloud Billing license distribution, Gemini Admin Console verification, Skill governance, and sign-in URL smoke testing. Pair with [Track A (Google Workspace)](setup_gemini_track_a_workspace.md) or [Track B (Microsoft 365)](setup_gemini_track_b_m365.md). | 30 to 45 minutes (three to five business days before workshop; 10 business days for Entra review or Day 2 connectors) |
| **Workshop attendee (zero coding)** | [Day 1: Start here](gemini_day1_workshop.md) | Safety rules and track picker linking to standalone [Day 1: Track A (Google Workspace)](gemini_day1_track_a_workspace.md) and [Day 1: Track B (Microsoft 365)](gemini_day1_track_b_m365.md) guides (Labs 0 through 6, 10-minute break, Gemini Notebook when enabled, and Lab 7 cleanup). | Three hours (half-day core session) |
| **Attendee post-workshop desk card (optional)** | [Attendee quick-reference card](attendee_quick_reference.md) | Optional one-page printable takeaway ([PDF](starter_pack/attendee_quick_reference.pdf)) linked from Lab 7 covering Memory versus Projects versus Skills, the four-part prompt formula, daily shortcuts, and support channels. | Two-minute desk reference |
| **Day 2 facilitator or architect** | [Day 2: Scale and migrate](day2_overview.md) | Modular Day 2 menu covering enterprise system connectors plus hands-on migration playbooks from Claude, Glean, ChatGPT Enterprise, and Microsoft 365 Copilot. | 30 to 180 minutes |
| **Engineering, finance, retail, operations, or IT lead** | [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) | Plug-and-play exercises (pairing step-by-step Console UI walkthroughs with CLI equivalents) for BigQuery (Public Preview), Atlassian Model Context Protocol (MCP) for Jira and Confluence, Salesforce, ServiceNow, Slack, bring-your-own Custom MCP servers (Preview), and Snowflake-managed MCP plus Retail ERP (Oracle NetSuite GA, Shopify Preview, SAP, and Workday), plus a Technical addendum. | 15 to 20 minutes hands-on per pre-configured connector (35 to 40 minutes end to end with admin verification) |
| **Existing Claude power users** | [Day 2B: Migrate from Claude](day2_migrate_claude.md) | Port Memories (via **Import with Gemini**), Projects, custom `SKILL.md` bundles, Claude Plugins, Artifacts, Scheduled Tasks, and MCP servers into Gemini, with third-party model governance for opt-in Claude 5.5 models. | 25 to 40 minutes |
| **Glean agent builders and IT leads** | [Day 2C: Migrate from Glean](day2_migrate_glean.md) | Triage active and seasonal agents (90-day lookback), convert Glean Auto mode (`spec.yaml`) and Workflow mode (`.json`) exports into owner-editable Gemini Skills and Scheduled Tasks, and plan read-only Glean MCP coexistence. | 45 to 90 minutes |
| **ChatGPT or Microsoft 365 Copilot teams** | [Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot](day2_migrate_chatgpt_copilot.md) | Extract ChatGPT Memory, convert Custom GPTs or Plugins and Microsoft 365 Copilot `declarativeAgent.json` manifests into Gemini Skills while keeping Microsoft 365 files in place. | 45 to 60 minutes |
| **Facilitator or workshop lead** | [Facilitator and support kit](facilitator_and_enablement_kit.md) | Pre-flight and Day 2 discovery checklist, 25-minute Day 1 keynote and Day 2 clinic runbooks, three email templates, live recovery cheat sheet, five-takeaway closeout recap, intake and Day 30 pulse templates, ongoing support paths, and scorecards. | Reference before and after delivery |

## Download practice files

Attendees get the highest Day 1 value working on their own non-sensitive inbox, calendar, and project files. Download the following synthetic practice files (do not unzip `.zip` archives—keep them compressed when uploading them into Gemini):

* **For workshop attendees:**
  * [Printable one-page Attendee Quick-Reference Card (PDF)](starter_pack/attendee_quick_reference.pdf) and [Role-based prompt swap pack](starter_pack/role_prompt_pack.md): Desk reference card plus Finance, Sales, Human Resources, Legal, and IT Operations swaps for Labs 2, 3, and 5—paired with five downloadable department Excel workbooks under `starter_pack/role_workbooks/` ([Finance](starter_pack/role_workbooks/finance_cost_center_variance.xlsx), [Sales](starter_pack/role_workbooks/sales_renewal_risk.xlsx), [Human Resources](starter_pack/role_workbooks/hr_hiring_velocity.xlsx), [Legal](starter_pack/role_workbooks/legal_vendor_compliance.xlsx), and [IT Operations](starter_pack/role_workbooks/it_ops_sla_incidents.xlsx)).
  * [Synthetic regional sales variance workbook (Excel)](starter_pack/variance_sample.xlsx) and [Synthetic regional sales variance table (CSV)](starter_pack/variance_sample.csv): Five-row synthetic quarterly regional sales revenue workbook for Lab 5 (exact expected shortfall: `-$141,000.00` across three rows; `-$68,000.00` or `-17.89%` for Central Enterprise when MidMarket is excluded).
  * [Optional Lab 0 workspace seeder Skill archive](starter_pack/workshop-seed-data.zip): Populate a clean **Gemini Workshop Sandbox** folder in three to four minutes on empty connected test accounts ([Workshop seed data Skill instructions](starter_pack/workshop-seed-data/SKILL.md)).
  * [Q4 operational priorities plan (PDF)](starter_pack/q4_operational_priorities_plan.pdf), [Customer escalation and Service Level Agreement (SLA) policy (PDF)](starter_pack/customer_escalation_sla_policy.pdf), and [Sample Cymbal Retail Request for Proposal (RFP) (PDF)](starter_pack/sample_rfp_cymbal_retail.pdf): Three single-page synthetic PDFs for Lab 6 Projects and Gemini Notebook synthesis.
  * [Backup Executive Meeting Prep Skill archive](starter_pack/backup_skills/exec-meeting-prep.zip) and [Backup Variance Action Check Skill archive](starter_pack/backup_skills/variance-action-check.zip): Pre-built backup Skill archives (`SKILL.md` at archive root) for facilitators if an attendee falls behind in Lab 3 or Lab 5.
* **For facilitators, IT administrators, data analysts, and Day 2 migration clinics:**
  * [Upload-blocked paste pack (facilitator backup)](starter_pack/fallback_paste_pack.md): Copy-paste text blocks for all three sample PDFs, the Lab 5 spreadsheet table, and manual `Create manually` instructions for both backup Skills (also nested under **Facilitator and support kit** in the workshop kit Doc; distributed by facilitators in meeting chat when corporate data loss prevention blocks browser uploads).
  * [Printable one-page IT administrator Day-0 readiness checklist (PDF)](starter_pack/admin_readiness_checklist.pdf) ([Markdown](starter_pack/admin_readiness_checklist.md)) and [Printable one-page Facilitator pocket runbook (PDF)](starter_pack/facilitator_pocket_runbook.pdf): Single-page sign-off sheet for Identity, Billing, and Security admins plus a second-monitor facilitator beat sheet and 30-second snag recovery card.
  * [Ready-to-copy intake poll and Day 30 pulse templates](starter_pack/intake_and_pulse_templates.md): Copy-pasteable Google Forms and Microsoft Forms templates for pre-workshop intake (Form 1) and Day 30 adoption measurement (Form 2).
  * [BigQuery demo dataset setup script (SQL)](starter_pack/setup_bigquery_demo.sql): Optional least-privilege SQL setup script (with dataset-scoped viewer setup, 30-day table expiration, and full Identity and Access Management [IAM] teardown) to copy Google's public `thelook_ecommerce` tables into a pilot dataset for Day 2A (Module 1).
  * [Day 2 migration practice samples](starter_pack/migration_samples/README.md): Complete synthetic practice pack covering Claude Steps 1 to 5 plus Plugin unbundling (`claude_plugin_sample.zip`), Glean Auto mode and Workflow mode exports, ChatGPT Enterprise Custom GPT (`chatgpt_custom_gpt_sample.md`), Microsoft 365 Copilot declarative agent (`m365_copilot_declarative_agent_sample.json`), and plain-text `customer_escalation_sla_policy.md`.

## Core half-day agenda

The core workshop runs in three hours (180 minutes) with zero coding prerequisites and a built-in 10-minute break:

| Block | Time | Focus |
| :--- | :--- | :--- |
| **Welcome and keynote** | 0:00-0:40 | Verify your company web sign-in link in a work browser profile (15 minutes), then introduce autonomous delegation with a five-minute live demo, enterprise trust controls, and transparent GA scope (25 minutes). |
| **Labs 0 through 3** | 0:40-1:40 | Connect Google Workspace or Microsoft 365 (Lab 0, 10 minutes), teach persistent Memory (Lab 1, 10 minutes), delegate a background meeting prep task with Canvas steering (Lab 2, 20 minutes), and save and export a reusable Skill (Lab 3, 20 minutes). |
| **Break and catch-up** | 1:40-1:50 | Stretch break (10 minutes) and quick facilitator catch-up using `exec-meeting-prep.zip` if needed. |
| **Labs 4 through 6** | 1:50-2:35 | Configure a weekly Scheduled Task (Lab 4, 10 minutes), verify exact spreadsheet calculations with **Not now** (or **Deny**) and **Allow** (or **Allow once**) safety gates (Lab 5, 20 minutes), and organize shared files for parallel work inside a Project (Lab 6, 15 minutes). |
| **Notebook and Lab 7 cleanup** | 2:35-3:00 | Synthesize curated documents in Gemini Notebook (15 minutes), recap the five core takeaways, and run Lab 7 workspace cleanup and ongoing support handoff (10 minutes). |

## Official documentation

Use the official Google Cloud documentation for live product updates and administrator reference:

* [Gemini Enterprise documentation](https://docs.cloud.google.com/gemini-enterprise/client)
* [Gemini Admin Console](https://gemini.admin.google.com)

## For workshop maintainers

Submit pull requests for additional enterprise connector modules (15 to 20 minutes hands-on once pre-configured, such as Databricks, Coupa, or Zendesk) in [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) or additional platform migration guides under [Day 2: Scale and migrate](day2_overview.md). Confirm all screenshots and sample datasets use synthetic data with zero customer identifiers, internal links, or credentials.
