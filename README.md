# Gemini Day 1 value workshop

Most enterprise AI pilots stall at single-turn chat because attendees never connect the assistant to live work data or repeatable team workflows. This self-contained Day 1 workshop kit moves teams from first sign-in to governed, autonomous workflows on their own **Google Workspace** or **Microsoft 365** data in three hours, with an optional three-hour afternoon build sprint.

All labs, administrator steps, and screenshots reflect the December 2026 **Gemini Enterprise** general availability (GA) release (Gemini on web and mobile, [Gemini Admin Console](https://gemini.admin.google.com), Skills, persistent Memory, Projects, Scheduled Tasks, verified spreadsheet calculations with human approval gates, and **Gemini Notebook**).

## Start here

Choose the guide that matches your role in the workshop:

| Role | Guide | What it covers | Time needed |
| :--- | :--- | :--- | :--- |
| **IT, identity, and billing admin** | [Admin setup and prerequisite checklist](setup_gemini.md) | Security Group check, pure Microsoft 365 and Entra ID topology, Cloud Billing license distribution, Gemini Admin Console verification, deny-by-default connector hardening, and sign-in URL smoke testing. | 30 to 45 minutes (three to five business days before workshop; one to two weeks for Entra review) |
| **Workshop attendee (zero coding)** | [Core Day 1 hands-on workshop guide](gemini_day1_workshop.md) | Hands-on labs (Labs 0 through 6), Gemini Notebook synthesis, and Lab 7 cleanup across **Track A (Google Workspace)**, **Track B (Microsoft 365)**, and a **Zero-Connector Fallback**. | Three hours (half-day core session) |
| **Day 2 facilitator or architect** | [Day 2: Scale and migrate overview](day2_overview.md) | Modular Day 2 menu covering enterprise system connectors plus hands-on migration playbooks from Claude and Glean. | 45 to 180 minutes |
| **Engineering, finance, ops, or IT lead** | [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) | Plug-and-play exercises for BigQuery (first-party), Atlassian Model Context Protocol (MCP) for Jira and Confluence, Salesforce, ServiceNow, Slack, and Bring-Your-Own Custom MCP servers, plus a Technical addendum. | 15 to 20 minutes per module |
| **Existing Claude power users** | [Day 2B: Migrate from Claude](day2_migrate_claude.md) | Port Memories, Projects, Custom `SKILL.md` bundles, Artifacts, Scheduled Tasks, and MCP servers into Gemini while keeping opt-in Claude 5.5 models available. | 30 to 45 minutes |
| **Glean agent builders and IT leads** | [Day 2C: Migrate from Glean](day2_migrate_glean.md) | Triage active agents, convert Glean Auto Mode (`spec.yaml`) and Workflow Mode (`.json`) exports into editable Gemini Skills and Scheduled Tasks, and plan read-only Glean MCP coexistence. | 45 to 90 minutes |
| **Facilitator or workshop lead** | [Facilitator, datasheet, quiz, and support kit](facilitator_and_enablement_kit.md) | Pre-flight checklist, keynote and five-minute live demo script, three email templates, live recovery cheat sheet, five-question knowledge check, ongoing support escalation paths, and 30-day adoption scorecard. | Reference before and after delivery |

## Download practice files

Attendees get the highest Day 1 value working on their own non-sensitive inbox, calendar, and project files. Download the following synthetic practice files (do not unzip `.zip` archives—keep them compressed when uploading them into Gemini):

* **For workshop attendees:**
  * [Synthetic regional sales variance workbook (Excel)](starter_pack/variance_sample.xlsx) and [Synthetic regional sales variance table (CSV)](starter_pack/variance_sample.csv): Five-row synthetic quarterly regional sales revenue workbook for Lab 5 (exact expected shortfall: `-$141,000.00` across three rows; `-$68,000.00` or `-17.89%` for Central Enterprise when MidMarket is excluded).
  * [Optional Lab 0 workspace seeder Skill archive](starter_pack/workshop-seed-data.zip): Populate a clean **Gemini Workshop Sandbox** folder in three to four minutes on empty connected test accounts ([Workshop seed data Skill instructions](starter_pack/workshop-seed-data/SKILL.md)).
  * [Q4 operational priorities plan (PDF)](starter_pack/q4_operational_priorities_plan.pdf), [Customer escalation and SLA policy (PDF)](starter_pack/customer_escalation_sla_policy.pdf), and [Sample Cymbal Retail RFP (PDF)](starter_pack/sample_rfp_cymbal_retail.pdf): Three single-page synthetic PDFs for Fallback tracks, Lab 6 Projects, and Gemini Notebook synthesis.
  * [Backup Executive Meeting Prep Skill archive](starter_pack/backup_skills/exec-meeting-prep.zip) and [Backup Variance Action Check Skill archive](starter_pack/backup_skills/variance-action-check.zip): Pre-built backup Skill archives for facilitators if an attendee falls behind in Lab 3 or Lab 5.
* **For IT administrators and data analysts only:**
  * [BigQuery demo dataset setup script (SQL)](starter_pack/setup_bigquery_demo.sql): Optional least-privilege SQL setup script (with dataset-scoped viewer setup, 30-day table expiration, and full IAM teardown) to copy Google's public `thelook_ecommerce` tables into a pilot dataset for Day 2A (Add-On 1).
  * [Day 2 migration practice samples](starter_pack/migration_samples/): Synthetic Claude memory export (`claude_exported_memories_sample.md`), Glean Auto Mode export (`glean_auto_mode_sample.zip`, `spec.yaml`, and `instructions.md`), and Glean Workflow Mode export (`glean_workflow_sample.json`) for running Day 2B and Day 2C without live legacy accounts.

## Core half-day agenda

The core workshop runs in three hours (180 minutes) with zero coding prerequisites:

| Block | Time | Focus |
| :--- | :--- | :--- |
| **Welcome and keynote** | 0:00-0:45 | Verify your company web sign-in link in a work browser profile (15 minutes), then introduce autonomous delegation with a five-minute live demo, enterprise trust controls, and transparent GA scope (30 minutes). |
| **Labs 0 through 3** | 0:45-1:45 | Connect Google Workspace or Microsoft 365 (Lab 0, 10 minutes), teach persistent Memory (Lab 1, 10 minutes), delegate a background meeting prep task with Canvas steering (Lab 2, 20 minutes), and save and export a reusable Skill (Lab 3, 20 minutes). |
| **Labs 4 through 6** | 1:45-2:30 | Configure a weekly Scheduled Task (Lab 4, 10 minutes), verify exact spreadsheet calculations with **Not now** (or **Deny**) and **Allow** (or **Allow once**) safety gates (Lab 5, 20 minutes), and organize shared files for parallel work inside a Project (Lab 6, 15 minutes). |
| **Notebook, quiz, and Lab 7 cleanup** | 2:30-3:00 | Synthesize curated documents in Gemini Notebook (15 minutes), complete the five-question knowledge check (five minutes), and run Lab 7 workspace cleanup and ongoing support handoff (10 minutes). |

## Official documentation

Use the official Google Cloud documentation for live product updates and administrator reference:

* [Gemini Enterprise documentation](https://docs.cloud.google.com/gemini-enterprise/client)
* [Gemini Admin Console](https://gemini.admin.google.com)

## For workshop maintainers

Submit pull requests for additional 15- to 20-minute connector modules (such as Snowflake, Workday, or SAP) in [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) or additional platform migration guides under [Day 2: Scale and migrate](day2_overview.md). Confirm all screenshots and sample datasets use synthetic data with zero customer identifiers, internal links, or credentials.
