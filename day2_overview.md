# Day 2: Scale and migrate with Gemini

**Audience:** Business power users, operations leads, platform architects, and IT administrators who completed the Day 1 core hands-on workshop  
**Duration:** Modular 45- to 180-minute tracks (select one or combine tracks to match your organization's tools and migration goals)  
**Prerequisite:** Completed **Admin setup and prerequisites** plus the **Day 1: Core hands-on lab guide** (active base suite connectors or Zero-Connector Fallback)

Day 1 proves immediate value across everyday email, calendar, documents, spreadsheets, and projects. Day 2 scales Gemini across two practical directions: connecting live enterprise systems of record and migrating existing workflows, memories, and custom agents from **Claude** or **Glean** without starting from scratch.

## Choose your Day 2 track

Use the following menu to assemble a focused Day 2 clinic tailored to your audience rather than forcing every attendee through modules that do not apply to their stack:

| Track | Subtab or file | Best for | Duration | Core Day 2 outcome |
| :--- | :--- | :--- | :--- | :--- |
| **Day 2A: Enterprise connectors** | [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) | Data analysts, Sales, IT Operations, Product, and Platform teams | 45 to 120 minutes | Connect BigQuery, Atlassian Model Context Protocol (MCP), Salesforce, ServiceNow, Slack, or a Custom MCP server behind per-tool approval gates |
| **Day 2B: Migrate from Claude** | [Day 2B: Migrate from Claude](day2_migrate_claude.md) | Teams moving Memories, Projects, Custom Skills, Artifacts, Scheduled Tasks, and MCP tools from Claude | 30 to 45 minutes | Port existing Claude work into Gemini in under 15 minutes per user while keeping opt-in Claude 5.5 models available inside enterprise governance |
| **Day 2C: Migrate from Glean** | [Day 2C: Migrate from Glean](day2_migrate_glean.md) | Organizations transitioning Glean Auto Mode agents, Workflow Mode `.json` agents, Collections, and Apps | 45 to 90 minutes | Triage active agents, convert Glean `spec.yaml` and `.json` exports into editable Gemini Skills and Scheduled Tasks, and plan phased coexistence |

## Pick a Day 2 delivery agenda

Select one of these three ready-to-run Day 2 session patterns based on customer priorities:

* **90-minute Migration clinic (Claude or Glean displacement):** 15-minute triage and architecture mapping; 45-minute hands-on conversion lab (Day 2B or Day 2C using live customer exports or `starter_pack/migration_samples/`); 20-minute live testing of migrated Skills with approval gates; 10-minute shared Skills catalog and cutover checklist.
* **Two-hour Connector deep dive (systems of record):** Select two high-priority enterprise connectors from Day 2A (for example, BigQuery plus Salesforce, or Atlassian MCP plus ServiceNow); verify least-privilege Identity and Access Management (IAM) and per-tool `Ask` policies; build and test one cross-system Skill per team.
* **Half-day Scale and migrate workshop (three hours):** Combine 90 minutes of Day 2A (two priority enterprise connectors) with 90 minutes of Day 2B or Day 2C (migrating each team's top two legacy Claude or Glean workflows into governed Gemini Skills and Scheduled Tasks).

## Practice without live Claude or Glean accounts

Every migration lab in Day 2B and Day 2C includes ready-to-use synthetic sample exports under `starter_pack/migration_samples/`:

* `claude_exported_memories_sample.md`: Synthetic five-section Claude memory export for testing safe Memory import and secret scrubbing.
* `glean_auto_mode_sample.zip` (and unpacked `glean_auto_mode_sample/spec.yaml` plus `instructions.md`): Synthetic Glean Auto Mode QBR preparation agent export.
* `glean_workflow_sample.json`: Synthetic Glean Workflow Mode escalation triage export containing an input form with `[[placeholder]]` variables, a schedule trigger, conditional branching, and a write action.

## Key principles across all Day 2 tracks

Apply these four guardrails across every Day 2 session to keep adoption high and risk low:

1. **Migrate value, not sprawl:** Audit active usage from the past 30 days first, retire dormant bots, and merge overlapping team prompts into one parameterized Gemini Skill.
2. **Keep business owners in control:** Have workflow owners import and own their converted Skills directly (rather than bulk-importing under a central service account) so teams can edit, refine, and version their own Skills immediately.
3. **Preserve least privilege:** Apply two-step deny-by-default tool scoping in Gemini Admin Console (**Organization = Block** first, then scoped **Workshop User Group** policies) for every new Day 2 connector or Custom MCP server.
4. **Separate durable context from repeatable procedures:** Keep **Memory** concise for personal rules, use **Projects** for shared reference files, and package step-by-step instructions plus helper scripts inside **Skills**.
