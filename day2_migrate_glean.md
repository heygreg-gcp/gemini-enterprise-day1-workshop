# Day 2C: Migrate from Glean Agents to Gemini

**Audience:** Glean Agent builders, operations leads, platform architects, and IT administrators transitioning Glean Agents, Collections, Apps, and connectors to Gemini Enterprise  
**Duration:** 45 to 90 minutes  
**Prerequisite:** Completed **Admin setup and prerequisites** plus Day 1 core labs (if you do not have a live Glean tenant during the workshop, use the synthetic Glean exports in `starter_pack/migration_samples/`)

Organizations adopting Gemini Enterprise alongside an existing Glean deployment often maintain dozens or hundreds of Glean Agents built by business teams. Moving those workflows successfully requires two things: converting active Glean Agent definitions into portable, user-editable Gemini **Skills** and **Scheduled Tasks**, and planning a phased transition that avoids bot sprawl, orphaned permissions, and risky all-at-once cutovers.

## Triage before migrating (the 80/20 rule)

Do not bulk-migrate every historical Glean Agent blindly. Enterprise migrations consistently find that 10% to 20% of agents drive over 80% of weekly value, while bulk service-account migrations strip edit rights from the business owners who built them. Complete this 10-minute triage first:

1. **Filter by 30-day active runs:** Export your Glean Agent usage report and retire dormant, duplicate, or single-run test agents instead of carrying sprawl into Gemini.
2. **Consolidate overlapping department bots:** Merge five near-identical regional QBR or ticket-triage agents into one parameterized Gemini **Skill** that accepts region, account, or timeframe as natural-language inputs.
3. **Preserve user edit ownership:** Avoid bulk-importing user-built agents under a single central IT service account, which locks business authors into view-only access. Instead, have workflow owners upload converted `.zip` Skills into their own workspace (**Customize > Skills > + Add skill > Upload**) and publish team-approved `.zip` bundles in a shared Google Drive, SharePoint, or Git **Skills Catalog**.
4. **Classify each surviving agent into one of three buckets:**
   * **Wave 1 (Direct Day 2 migration):** Conversational **Auto Mode** agents, **Workflow Mode** agents with Chat, Input Form, or Schedule triggers, and Glean **Collections** or **Apps** over Google Workspace, Microsoft 365, BigQuery, Jira, Confluence, Salesforce, ServiceNow, or Slack.
   * **Wave 2 (Coexistence via read-only MCP):** Agents querying long-tail legacy systems not yet connected directly to Gemini—bridge these temporarily using Glean's read-only **Glean MCP Server** while native connectors come online.
   * **Wave 3 (Engineering redesign):** Event-driven webhook triggers, headless API pipelines (`/rest/api/v1/agents/runs`), or proprietary OpenAPI Custom Actions requiring Cloud Run MCP wrappers or Agent Development Kit (ADK) services.

## Map Glean components to Gemini

Glean Agent Builder exports two distinct formats depending on how an agent was built. Use the following mapping table to translate every Glean building block cleanly into Gemini:

| Glean component | Glean export format | Gemini target | Conversion strategy |
| :--- | :--- | :--- | :--- |
| **Agent Builder: Auto Mode** | `.zip` archive containing `spec.yaml` and `instructions.md` | **Skill** (`<skill-name>.zip` with `SKILL.md`) | Map `spec.yaml` metadata into YAML frontmatter (`name` and `description`) and rewrite `instructions.md` tool calls to live Gemini connectors |
| **Agent Builder: Workflow Mode** | `.json` workflow configuration (triggers, steps, branches, loops, tools) | **Skill** (multi-phase instructions plus optional helper scripts) | Convert `[[placeholder]]` form inputs into Skill parameters, turn fan-out branches into parallel work, and gate all write steps with Phase 2 approval |
| **Chat Message and Input Form triggers (`[[placeholder]]`)** | Embedded in `spec.yaml` or `.json` | Skill invocation (`/skill-name`) with required input prompts | Instruct the Skill to verify required inputs (or ask once in chat if missing) before executing |
| **Schedule triggers** | Agent Library schedule settings | **Scheduled Tasks** (cloud execution) | Recreate cadence in **Scheduled** after pausing the Glean schedule; note the 14-day interactive session renewal rule |
| **Glean Collections and Apps** | Curated document lists plus app prompts | **Projects** (shared files plus instructions) and **Gemini Notebook** (cited Q&A) | Move static reference files into a Gemini Project or Notebook for grounded citations and Studio outputs |
| **External Remote MCP servers** | Glean Admin remote MCP config | Gemini Admin Console **Library > Connectors > + Add MCP Server** | Re-register centrally with OAuth 2.0 plus PKCE, HTTP Basic disabled, and deny-by-default tool policies |
| **Custom Actions (OpenAPI specs)** | OpenAPI YAML or JSON action specs | Built-in 65+ Gemini connectors, or Cloud Run **Custom MCP** server | Replace with built-in connectors where available (Jira, Salesforce, ServiceNow, Slack); wrap proprietary internal REST APIs in a lightweight OAuth 2.0 MCP server |
| **Legacy long-tail knowledge (transition bridge)** | Managed **Glean MCP Server** (OAuth 2.1 plus PKCE, read-only) | Temporary **Custom MCP** connector in Gemini Admin Console | Expose read-only Glean search and read-only agents during a 30- to 90-day transition so users work in Gemini immediately without big-bang cutover risk |

## Exercise 1: Convert a Glean Auto Mode agent (15 minutes)

Glean **Auto Mode** agents export as a `.zip` package containing `spec.yaml` (agent ID, name, description, triggers, and tools) and `instructions.md` (system prompt). Follow these steps to convert an Auto Mode export into a governed Gemini Skill:

1. **Export from Glean:** In Glean **Agent Builder**, open your target **Auto Mode** agent (requires Viewer or Edit access plus agent-creation permission) and export its `.zip` bundle (`spec.yaml` and `instructions.md`).
   * **Practicing without Glean?** Use `starter_pack/migration_samples/glean_auto_mode_sample.zip` (or view the unpacked `spec.yaml` and `instructions.md` inside `starter_pack/migration_samples/glean_auto_mode_sample/`).
2. **Scrub sensitive details:** Inspect `spec.yaml` and `instructions.md` to confirm zero hardcoded API tokens, private webhook URLs, or confidential customer records remain.
3. **Convert inside Gemini:** Open a **New** task in Gemini, select **+ > Upload files**, attach `glean_auto_mode_sample.zip` (or paste `spec.yaml` and `instructions.md` directly if browser data loss prevention [DLP] blocks uploads), and enter:

```markdown
Convert this exported Glean Auto Mode agent (`spec.yaml` and `instructions.md`) into a reusable Gemini Skill following the open `SKILL.md` standard.
1. Create clean YAML frontmatter with a lowercase kebab-case `name` (64 characters or fewer) and an imperative `description` stating both when to use the skill and when not to use it.
2. Replace Glean-specific search or tool names with live Gemini connectors (Google Workspace or Microsoft 365, plus Jira, Confluence, Salesforce, ServiceNow, Slack, or BigQuery where relevant; include a graceful fallback when an optional connector is not connected).
3. Keep all business rules, required inputs (`[[placeholder]]` fields), and output templates intact.
4. Add a mandatory Phase 2 human approval pause before any write action (such as creating an email draft, posting a message, or updating a ticket), and never send emails automatically.
5. Present the converted `SKILL.md` cleanly and offer to save it as an active Gemini Skill right now.
```

4. **Activate and verify:** Select **Create skill** on Gemini's inline card (or copy the generated `SKILL.md` into **Customize > Skills > + Add skill > Create manually**), wait roughly 15 seconds for the safety scan, open **Customize > Skills** to verify the Skill is **Active**, and run one test prompt via `/<skill-name>` using synthetic data.

## Exercise 2: Convert a Glean Workflow Mode `.json` agent (20 minutes)

Glean **Workflow Mode** agents export as a structured `.json` file containing explicit triggers (Input Form, Schedule), sequential steps, conditional branches, loops, and tool bindings. Follow these steps to convert a multi-step workflow into a parameterized Gemini Skill plus Scheduled Task:

1. **Export from Glean:** In Glean **Agent Builder**, open your **Workflow Mode** agent and select **Export** to download its `.json` configuration.
   * **Practicing without Glean?** Use `starter_pack/migration_samples/glean_workflow_sample.json` (a synthetic Customer Escalation Triage workflow with `[[account_name]]` and `[[severity_level]]` form inputs, a Monday morning schedule option, conditional SLA escalation branching, and an email draft action).
2. **Convert the workflow JSON into a Skill:** Open a **New** task in Gemini, attach `glean_workflow_sample.json` with **+** (or paste the JSON directly), and send:

```markdown
Analyze this exported Glean Workflow Mode JSON configuration and convert it into a production-ready Gemini Skill plus a companion migration checklist:
1. Extract every trigger (`INPUT_FORM` placeholders, `SCHEDULE` cadence, or `CHAT_MESSAGE` parameters) and list them clearly as Skill inputs—instruct Gemini to ask the user for any missing required inputs before starting.
2. Translate every workflow step, conditional branch, and loop into numbered Skill phases. Use parallel research where independent lookups can run concurrently, and use exact code-based decimal calculations for any numeric SLA, score, or revenue checks.
3. Map every Glean tool or action to its Gemini connector equivalent, and flag any unsupported event trigger, webhook, or proprietary OpenAPI action in a short "Admin follow-up required" table.
4. Wrap every write action (email draft, ticket comment, channel post) inside a mandatory Phase 2 human approval gate—never send external communications automatically.
5. Output the finished `SKILL.md` and offer to save it as a reusable Gemini Skill.
```

3. **Create the Skill and test a dry run:** Select **Create skill**, wait for the safety scan, and run `/<skill-name>` in a **New** task with sample inputs (for example: `Account: Cymbal Retail, Severity: Priority 1, using my starter_pack escalation policy PDF`). Confirm Gemini follows the exact conditional branch and stops at the Phase 2 approval gate without creating stray writes.
4. **Migrate any Schedule trigger:** If the Glean workflow ran on a recurring schedule, pause the schedule in Glean's Agent Library first, confirm your time zone under **Settings > Personal > Timezone**, and create the matching cloud schedule in Gemini **Scheduled** invoking `/<skill-name>`. Remember that unattended Scheduled Tasks pause automatically after 14 days without an interactive Gemini session and resume on next sign-in.

## Exercise 3: Migrate Collections, Apps, and plan phased coexistence (15 minutes)

Handle non-agent Glean assets and long-tail connectors cleanly using these three patterns:

1. **Move Glean Collections and Apps to Projects and Gemini Notebook:**
   * **Ongoing working spaces (Glean Apps with team rules plus living docs):** Create a Gemini **Project**, upload or link the curated documents from Google Drive (or upload local copies on Microsoft 365), and paste the Glean App prompt rules into the Project's standing instructions.
   * **Grounded Q&A and executive synthesis (Glean Knowledge Collections):** Create a **Gemini Notebook**, add the curated PDFs, Docs, or web sources, and run inline-cited Q&A or generate Studio outputs (**Audio Overview**, **Mind Map**, **Slide Deck**, **Quiz**, or **Reports**).
2. **Re-register external Remote MCP servers:** Any remote MCP server previously linked to Glean registers directly under **Gemini Admin Console > Library > Connectors > + Add MCP Server** using OAuth 2.0 with PKCE enabled, HTTP Basic disabled, and **Organization = Block** followed by scoped **Workshop User Group** tool rules.
3. **Optional phased coexistence bridge (Glean MCP Server: IT administrator pattern):**
   * During a 30- to 90-day transition, Glean's managed **Glean MCP Server** (under Glean **Admin Console > Platform > Glean MCP server**) supports **OAuth 2.1 with PKCE** and exposes read-only Glean enterprise search and read-only agents (Glean blocks write tools from MCP exposure by design).
   * IT administrators can optionally register Glean's read-only MCP endpoint as a temporary Custom MCP connector in Gemini Admin Console (per-user OAuth 2.0 plus PKCE, respecting each user's live permissions) so employees adopt Gemini on Day 1 without losing read access to long-tail connectors awaiting native cutover. Decommission the bridge once priority connectors and Skills cut over.

## Understand honest architectural differences and migration boundaries

Set accurate expectations with stakeholders before starting a large Glean migration by reviewing these four architectural shifts:

| Area | Glean architecture | Gemini Enterprise architecture (December 2026 GA) | Recommended Day 2 guidance |
| :--- | :--- | :--- | :--- |
| **Search and permissions model** | Pre-crawled external Enterprise Knowledge Graph mirroring source ACLs | Live API queries at runtime under each user's real-time source permissions (zero duplicate data index or crawl lag) | Emphasize zero stale permissions and zero external crawler API quotas; pair live Workspace or Microsoft 365 connectors with BigQuery and scoped Drive or SharePoint folders for broad analytics |
| **Event and webhook triggers** | Supports Slack, Jira, webhook, and headless REST API (`/rest/api/v1/agents/runs`) triggers | Interactive tasks and time-based **Scheduled Tasks** at GA; native event triggers and headless Agent2Agent (A2A) integrations target 2027 roadmap (subject to change) | Migrate Chat, Input Form, and Schedule agents in Wave 1; route event-driven webhook automations to Cloud Run, Agent Development Kit (ADK), or Workspace Studio |
| **Custom OpenAPI Actions** | Direct OpenAPI spec import inside Glean Action Builder | 65+ built-in connectors plus remote **Custom MCP** servers (Preview) | Replace standard SaaS actions with built-in Gemini connectors first; wrap proprietary internal REST APIs in a lightweight Cloud Run MCP server behind OAuth 2.0 plus PKCE |
| **Central Agent Library publishing** | Admin-published company Agent Library | User-to-user `.zip` Skill sharing (**Download** and **Upload**) plus admin governance (**Library > Skills**: review, disable, delete); org-wide admin Skill publishing is post-GA | Host vetted, converted `.zip` Skills in a shared Drive, SharePoint, or internal Git **Skills Catalog** so every team member installs an editable copy |

**Checkpoint:** You triaged active Glean agents into three migration waves, converted at least one Auto Mode (`spec.yaml` plus `instructions.md`) or Workflow Mode (`.json`) export into an active Gemini Skill with Phase 2 approval gates, tested it live, and documented any Wave 2 coexistence or Wave 3 redesign items for IT.
