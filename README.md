# Gemini Day 1 value workshop

Most enterprise AI pilots stall at single-turn chat because attendees never connect the assistant to live work data or repeatable team workflows. This self-contained workshop kit moves teams from first sign-in to governed, autonomous workflows on their own **Google Workspace** or **Microsoft 365** data in three hours, with an optional three-hour afternoon build sprint and modular **Day 2: Scale and migrate** tracks for enterprise connectors plus **Claude** and **Glean** migrations.

All labs, administrator steps, and screenshots reflect the December 2026 **Gemini Enterprise** general availability (GA) release (Gemini on web and mobile, [Gemini Admin Console](https://gemini.admin.google.com), Skills, persistent Memory, Projects, Scheduled Tasks, verified spreadsheet calculations with human approval gates, and **Gemini Notebook**).

## Start here

Choose the guide that matches your role in the workshop:

| Role | Guide | What it covers | Time needed |
| :--- | :--- | :--- | :--- |
| **IT, identity, and billing admin** | [Admin setup and prerequisites](setup_gemini.md) | Security Group check, pure Microsoft 365 and Entra ID topology, Cloud Billing license distribution, Gemini Admin Console verification, Skill governance, deny-by-default connector hardening, and sign-in URL smoke testing. | 30 to 45 minutes (three to five business days before workshop; one to two weeks for Entra review) |
| **Workshop attendee (zero coding)** | [Day 1: Core hands-on lab guide](gemini_day1_workshop.md) | Hands-on labs (Labs 0 through 6), Gemini Notebook synthesis, and Lab 7 cleanup across **Track A (Google Workspace)**, **Track B (Microsoft 365)**, and a **Zero-Connector Fallback**. | Three hours (half-day core session) |
| **Day 2 facilitator or architect** | [Day 2: Scale and migrate](day2_overview.md) | Modular Day 2 menu covering enterprise system connectors plus hands-on migration playbooks from Claude and Glean. | 30 to 180 minutes |
| **Engineering, finance, operations, or IT lead** | [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) | Plug-and-play exercises for BigQuery (Public Preview), Atlassian Model Context Protocol (MCP) for Jira and Confluence, Salesforce, ServiceNow, Slack, and bring-your-own Custom MCP servers (Preview), plus a Technical addendum. | 15 to 20 minutes per module |
| **Existing Claude power users** | [Day 2B: Migrate from Claude](day2_migrate_claude.md) | Port Memories (via **Import with Gemini**), Projects, custom `SKILL.md` bundles, Artifacts, Scheduled Tasks, and MCP servers into Gemini, with third-party model governance for opt-in Claude 5.5 models. | 25 to 40 minutes |
| **Glean agent builders and IT leads** | [Day 2C: Migrate from Glean](day2_migrate_glean.md) | Triage active and seasonal agents (90-day lookback), convert Glean Auto mode (`spec.yaml`) and Workflow mode (`.json`) exports into owner-editable Gemini Skills and Scheduled Tasks, and plan read-only Glean MCP coexistence. | 45 to 90 minutes |
| **Facilitator or workshop lead** | [Facilitator, quiz, and support kit](facilitator_and_enablement_kit.md) | Pre-flight and Day 2 discovery checklist, Day 1 keynote and Day 2 clinic runbooks, three email templates, live recovery cheat sheet, Day 1 and Day 2 knowledge checks, ongoing support paths, and adoption plus cutover scorecards. | Reference before and after delivery |

## Download practice files

Attendees get the highest Day 1 value working on their own non-sensitive inbox, calendar, and project files. Download the following synthetic practice files (do not unzip `.zip` archives—keep them compressed when uploading them into Gemini):

* **For workshop attendees:**
  * [Synthetic regional sales variance workbook (Excel)](starter_pack/variance_sample.xlsx) and [Synthetic regional sales variance table (CSV)](starter_pack/variance_sample.csv): Five-row synthetic quarterly regional sales revenue workbook for Lab 5 (exact expected shortfall: `-$141,000.00` across three rows; `-$68,000.00` or `-17.89%` for Central Enterprise when MidMarket is excluded).
  * [Optional Lab 0 workspace seeder Skill archive](starter_pack/workshop-seed-data.zip): Populate a clean **Gemini Workshop Sandbox** folder in three to four minutes on empty connected test accounts ([Workshop seed data Skill instructions](starter_pack/workshop-seed-data/SKILL.md)).
  * [Q4 operational priorities plan (PDF)](starter_pack/q4_operational_priorities_plan.pdf), [Customer escalation and Service Level Agreement (SLA) policy (PDF)](starter_pack/customer_escalation_sla_policy.pdf), and [Sample Cymbal Retail Request for Proposal (RFP) (PDF)](starter_pack/sample_rfp_cymbal_retail.pdf): Three single-page synthetic PDFs for Fallback tracks, Lab 6 Projects, and Gemini Notebook synthesis.
  * [Backup Executive Meeting Prep Skill archive](starter_pack/backup_skills/exec-meeting-prep.zip) and [Backup Variance Action Check Skill archive](starter_pack/backup_skills/variance-action-check.zip): Pre-built backup Skill archives for facilitators if an attendee falls behind in Lab 3 or Lab 5.
* **For IT administrators, data analysts, and Day 2 migration clinics:**
  * [BigQuery demo dataset setup script (SQL)](starter_pack/setup_bigquery_demo.sql): Optional least-privilege SQL setup script (with dataset-scoped viewer setup, 30-day table expiration, and full Identity and Access Management [IAM] teardown) to copy Google's public `thelook_ecommerce` tables into a pilot dataset for Day 2A (Module 1).
  * [Day 2 migration practice samples](starter_pack/migration_samples/README.md): Complete synthetic practice pack covering Claude Steps 1 to 5 (Memories with scrub drills, Project, Custom Skill `.zip` and `SKILL.md`, HTML Artifact, and Schedule prompt), Glean Auto mode and Workflow mode exports, and plain-text `customer_escalation_sla_policy.md`.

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
