# Day 2: Scale and migrate with Gemini

**Audience:** Business power users, operations leads, platform architects, and IT administrators who completed the Day 1 core hands-on workshop  
**Duration:** Modular 30- to 180-minute tracks (select one or combine tracks to match your organization's tools and migration goals)  
**Prerequisite:** Completed [Admin setup and prerequisites](setup_gemini.md) and the [Day 1: Core hands-on lab guide](gemini_day1_workshop.md) (active base suite connectors or zero-connector fallback)  
**Last updated:** December 15, 2026

Day 1 proves immediate value across everyday email, calendar, documents, spreadsheets, and projects. Day 2 scales Gemini in two practical directions: connecting live enterprise systems of record and migrating existing workflows, memories, and custom agents from **Claude**, **Glean**, **ChatGPT Enterprise**, or **Microsoft 365 Copilot** without starting from scratch.

## Choose your Day 2 track

Use the following menu to assemble a focused Day 2 clinic tailored to your audience rather than forcing every attendee through modules that do not apply to their stack:

| Track | Subtab or file | Best for | Duration | Core Day 2 outcome |
| :--- | :--- | :--- | :--- | :--- |
| **Day 2A: Enterprise connectors** | [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) | Data analysts, sales, IT operations, product, and platform teams | 15 to 20 minutes hands-on per pre-configured connector (35 to 40 minutes end to end with admin verification) | Connect BigQuery, Atlassian Model Context Protocol (MCP), Salesforce, ServiceNow, Slack, or a custom MCP server behind per-tool approval gates |
| **Day 2B: Migrate from Claude** | [Day 2B: Migrate from Claude](day2_migrate_claude.md) | Teams moving memories, projects, custom skills, artifacts, schedules, and MCP tools from Claude | 25 to 40 minutes | Port core Claude assets in 20 to 25 minutes per user while keeping opt-in Claude 5.5 models available under admin governance (metered pay-as-you-go billing applies) |
| **Day 2C: Migrate from Glean** | [Day 2C: Migrate from Glean](day2_migrate_glean.md) | Organizations transitioning Glean Auto mode agents, Workflow mode `.json` agents, Collections, and Verified Answers | 45 to 90 minutes | Triage active and seasonal agents, convert Glean exports into editable Gemini Skills and Scheduled Tasks, and plan phased coexistence |
| **Day 2D: Migrate from ChatGPT and Copilot** | [Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot](day2_migrate_chatgpt_copilot.md) | Teams moving ChatGPT Custom GPTs, Plugins, Projects, or Microsoft 365 Copilot declarative agents (`declarativeAgent.json`) | 45 to 60 minutes | Port ChatGPT Memory and Custom GPTs or Copilot declarative agents into governed Gemini Skills while keeping Microsoft 365 files in place |

## Pick a Day 2 delivery agenda

Select one of these four ready-to-run Day 2 session patterns based on customer priorities:

* **30- to 40-minute single-track Claude clinic:** Five-minute guardrail framing; 25-minute hands-on Day 2B conversion; 10-minute live `/` test, cleanup, and model-picker reset to **Auto**.
* **90-minute migration clinic (Claude, Glean, ChatGPT Enterprise, or Microsoft 365 Copilot):** 15-minute triage (90-day lookback) and architecture mapping; 45-minute hands-on conversion lab (Day 2B, Day 2C, or Day 2D using live customer exports or `starter_pack/migration_samples/`); 15-minute live testing of converted Skills with approval gates and workspace cleanup; 15-minute closeout combining the five-minute Form 3 Day 2 quiz with the shared Skills Catalog and cutover checklist.
* **Two-hour connector deep dive (systems of record):** 15-minute governance and deny-by-default policy review; 35- to 40-minute Connector 1 admin verification and hands-on lab (15 to 20 minutes hands-on once pre-configured); 10-minute break; 35- to 40-minute Connector 2 verification and hands-on lab; 15-minute cross-system Skill review, five-minute Form 3 Day 2 quiz, and handoff.
* **Three-hour scale and migrate workshop:** 10-minute welcome and scope alignment; 70-minute Day 2A session covering two priority enterprise connectors (35 minutes each including admin verification); 10-minute break; 70-minute Day 2B, Day 2C, or Day 2D conversion lab and live approval-gate testing; 20-minute closeout covering the five-minute Form 3 Day 2 quiz, shared Skills Catalog, workspace cleanup, and cutover checklist.

## Practice without live legacy accounts

Every migration lab in Day 2B, Day 2C, and Day 2D includes ready-to-use synthetic sample exports under `starter_pack/migration_samples/` (facilitators share this folder via the workshop link; see `starter_pack/migration_samples/README.md` for Windows Notepad and Mac TextEdit opening instructions):

* **Claude migration samples (`Day 2B`):** `claude_exported_memories_sample.md` (includes synthetic scrub drills), `claude_project_export_sample.md`, `claude_custom_skill_sample.zip` (and unpacked `claude_custom_skill_sample/SKILL.md`), `claude_plugin_sample.zip` (unbundling drill with `.claude-plugin/plugin.json`, `SKILL.md`, `.mcp.json`, and `hooks/hooks.json`), `claude_artifact_sample.html`, and `claude_scheduled_task_sample.md`.
* **Glean migration samples (`Day 2C`):** `glean_auto_mode_sample.zip` (with unpacked `spec.yaml` and `instructions.md` for a quarterly business review [QBR] agent), `glean_workflow_sample.json` (escalation triage with input form, conditional branch, redacted email and URL drills, and a Wave 3 OpenAPI action), and `customer_escalation_sla_policy.md` (plain-text companion to `starter_pack/customer_escalation_sla_policy.pdf`).
* **ChatGPT Enterprise and Microsoft 365 Copilot samples (`Day 2D`):** `chatgpt_custom_gpt_sample.md` (exported Memory scrub drills, Custom GPT instructions, and an external OpenAPI action) and `m365_copilot_declarative_agent_sample.json` (`declarativeAgent.json` v1.4 manifest with `OneDriveAndSharePoint`, `TeamsAndOutlook`, and a Wave 3 ERP action).

## Key principles across all Day 2 tracks

Apply these four guardrails across every Day 2 session to keep adoption high and risk low:

1. **Migrate value, not sprawl:** Audit 90-day active usage plus seasonal (quarterly or annual) agents first, retire dormant bots, and consolidate overlapping prompts into one parameterized Gemini Skill.
2. **Keep business owners in control:** Have workflow owners upload and own their converted Skills directly (rather than bulk-importing under a central service account) so teams keep edit rights immediately.
3. **Preserve least privilege:** Apply two-step deny-by-default tool scoping in Gemini Admin Console (**Organization = Block** and **Access for new tools = Block** first, then scoped **Workshop User Group** rules) for every new Day 2 connector or custom MCP server.
4. **Separate durable context from repeatable procedures:** Keep **Memory** concise for personal rules, use **Projects** for shared reference files, and package step-by-step instructions plus helper scripts inside **Skills**.
