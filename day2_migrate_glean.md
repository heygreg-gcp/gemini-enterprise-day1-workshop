# Day 2C: Migrate from Glean Agents to Gemini

**Audience:** Glean Agent builders, operations leads, platform architects, and IT administrators transitioning Glean Agents, Collections, Verified Answers, and connectors to Gemini Enterprise  
**Duration:** 45 to 60 minutes hands-on (90 minutes as a full migration clinic with live triage, approval testing, and cutover planning)  
**Prerequisite:** Completed [Admin setup and prerequisites](setup_gemini.md) and Day 1 core labs (practicing without a live Glean tenant? Use the synthetic samples in `starter_pack/migration_samples/`)  
**Last updated:** December 29, 2026

Organizations adopting Gemini Enterprise alongside Glean often maintain dozens or hundreds of business-built Glean Agents. Migrating cleanly requires two disciplines: converting active Glean Agent exports into portable, owner-editable Gemini **Skills** and **Scheduled Tasks**, and planning a phased transition that avoids bot sprawl, permission surprises, and risky all-at-once cutovers.

**Note (pilot scope and no coding required):** As of December 9, 2026, general availability (GA) runs on Global data residency for non-regulated workloads; check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) before scheduling regulated or regional-residency migrations. Business users do not need coding skills for Exercises 1 and 2—Gemini translates structured `.yaml` and `.json` exports into plain-English Skills automatically, and IT-only sections are marked **[IT Administrator]**. On Windows, open the context menu on `.yaml`, `.md`, or `.json` sample files and select **Open with > Notepad** (on Mac, use **TextEdit**) to inspect and copy text cleanly.

**Source-platform caveat (Glean UI, export schemas, and 48-hour check):** Exact Agent Builder menu paths, export permissions, and JSON or YAML field names vary by Glean release version, feature flags, and tenant role policies. Real Glean Workflow `.json` exports often include deeper nested step IDs and datasource identifiers than the simplified synthetic samples in `starter_pack/migration_samples/`. Because Gemini translates exports semantically rather than through a fixed schema parser, real exports convert cleanly even when field names differ. Ask one volunteer builder or administrator to export one live agent 48 hours before a migration clinic to verify export rights and browser upload rules, and use `starter_pack/migration_samples/` as the workshop fallback if vendor permissions are still pending.

## Triage active and seasonal agents first (10 minutes)

Do not bulk-migrate every historical Glean Agent blindly. Enterprise migrations consistently find that 10% to 20% of agents drive over 80% of weekly value, while bulk service-account migrations strip edit rights from the business owners who built them. Complete this 10-minute triage first:

1. **Pull a 90-day usage report plus seasonal tags ([IT Administrator] or Insights Moderator):** In **Glean Admin Console > Insights > Agents**, download usage metrics as CSV (default metrics use a trailing 28-day window—extend to **90 days** so high-value quarterly business review [QBR], quarterly close, and compliance agents are not accidentally retired). For fleets over 50 agents, query Glean Customer Event logs (`WORKFLOW_RUN` events) or `/rest/api/v1/insights`.
2. **Consolidate overlapping department bots:** Merge five near-identical regional QBR or ticket-triage agents into one parameterized Gemini **Skill** that accepts region, account, or quarter as inputs.
3. **Preserve business owner edit rights:** Avoid bulk-importing user-built agents under a single central IT service account, which locks original authors into view-only access. Have workflow owners create or upload their converted Skills directly in **Customize > Skills** and host approved `.zip` bundles (plus plain-text `SKILL.md` copies) in a read-only, maintainer-controlled Drive, SharePoint, or Git **Skills Catalog**.
4. **Classify every surviving agent into three waves:**
   * **Wave 1 (Direct Day 2 migration):** Conversational **Auto mode** agents, **Workflow mode** agents with Chat, Input Form, or Schedule triggers, and Glean **Collections** (plus legacy Glean Apps and Verified Answers) over Google Workspace, Microsoft 365, BigQuery, Jira, Confluence, Salesforce, ServiceNow, or Slack.
   * **Wave 2 (Temporary coexistence bridge):** Agents querying non-regulated long-tail legacy systems not yet connected directly to Gemini—optionally bridge these via a tightly scoped read-only **Glean Model Context Protocol (MCP) server** (Preview Custom MCP) for 30 to 90 days while built-in connectors come online.
   * **Wave 3 (Engineering redesign):** Event-driven webhook triggers, headless REST API pipelines (`/rest/api/v1/agents/runs`, `/runs/wait`, `/stream`), mission-critical headless cron jobs, Custom Indexing API datasources, or proprietary OpenAPI Custom Actions requiring Cloud Run MCP wrappers or Agent Development Kit (ADK) services.

## Map Glean components to Gemini

Glean Agent Builder exports two distinct formats depending on how an agent was built. Use the following mapping table to translate every Glean asset cleanly into Gemini:

| Glean component | Source export format | Gemini target | Conversion strategy |
| :--- | :--- | :--- | :--- |
| **Agent Builder: Auto mode** | `.zip` with `spec.yaml`, `instructions.md`, plus optional `skills/` and `subagents/` | **Skill** (`<skill-name>.zip` with `SKILL.md`) | Map `spec.yaml` metadata into YAML frontmatter (`name` and `description`), preserve bundled `skills/` and `subagents/`, and rewrite tool calls to live Gemini connectors |
| **Agent Builder: Workflow mode** | `.json` workflow (triggers, steps, branches, loops, tools; URLs stripped and emails obfuscated on export) | **Skill** (multi-phase instructions plus optional helper scripts) | Restore redacted URLs and emails, map `[[placeholder]]` inputs into Skill parameters, and back every write step with Admin Console `Ask` or `Block` tool policies |
| **Chat Message and Input Form triggers (`[[placeholder]]`)** | Embedded in `spec.yaml` or `.json` | Skill invocation (`/<skill-name>`) with required input checks | Instruct the Skill to verify every required input (or ask once in chat if missing) before running |
| **Schedule triggers** | Agent Library personal schedules (`Allow agent to run on a schedule`) | **Scheduled Tasks** (cloud execution) | Disable scheduling on the Glean agent (to stop all subscribers' duplicates) and recreate in Gemini **Scheduled**; route mission-critical headless cron jobs to Wave 3 |
| **Collections, Verified Answers, and legacy Glean Apps** | Collections API (`/rest/api/v1/listcollections`), Answers API, or manual audit | **Projects** (living instructions plus linked files) and **Gemini Notebook** (cited Q&A) | Audit document permissions first so mixed-access files are not over-shared; move living rules into Projects and curated Q&A sources into Notebook |
| **External Remote MCP servers** | Glean Admin remote MCP config | Gemini Admin Console **Library > Connectors > + Add MCP Server** (Preview) | Re-register centrally with OAuth 2.0 plus Proof Key for Code Exchange (PKCE), HTTP Basic disabled, and deny-by-default tool rules |
| **Custom Actions (OpenAPI specs)** | OpenAPI YAML or JSON action specs (`OAuth User`, `OAuth Admin`, or `None`) | 65+ built-in Gemini connectors, or Cloud Run **Custom MCP** (Preview) | Replace standard software-as-a-service (SaaS) actions with built-in connectors; wrap proprietary internal APIs in OAuth 2.0 MCP servers (note `OAuth Admin` actions may need per-user permission mapping) |
| **Long-tail knowledge (Wave 2 bridge)** | **Glean MCP server** (OAuth 2.1 Static Client plus PKCE) | Temporary **Custom MCP** connector (Preview) in Gemini Admin Console | Enforce read-only tool allowlists on **both** Glean and Gemini sides with a 30- to 90-day sunset date |

## Exercise 1: Convert a Glean Auto mode agent (15 minutes)

Glean **Auto mode** agents export as a `.zip` package containing `spec.yaml`, `instructions.md`, and any optional nested `skills/` or `subagents/` folders (teams managing 50+ agents as code can also sync `.glean/agents/` via Git). Follow these steps to convert an Auto mode export into an active Gemini Skill:

1. **Export from Glean:** In Glean **Agent Builder**, open your target **Auto mode** agent (published agents require Viewer or Edit access plus agent-creation rights; never-published drafts require Edit access; Admins and Agent Moderators can export any agent) and export its `.zip` bundle.
   * **Practicing without Glean?** Use `starter_pack/migration_samples/glean_auto_mode_sample.zip` (or open the unpacked `spec.yaml` and `instructions.md` inside `starter_pack/migration_samples/glean_auto_mode_sample/`).
2. **Inspect and scrub sensitive details:** Unpack or review every file (`spec.yaml`, `instructions.md`, and any nested `skills/` or `subagents/`) on an IT-managed device to confirm zero hardcoded API tokens, private webhook URLs, or regulated customer records remain.
3. **Convert inside Gemini:** Open a **New** task in Gemini, select **+ > Attach file** to attach `glean_auto_mode_sample.zip` (if corporate data loss prevention [DLP] restricts local file uploads, do not bypass DLP for confidential data—ask IT to allowlist your managed tenant URL, or for this synthetic sample paste the unpacked `spec.yaml` and `instructions.md` text directly), and enter:

```markdown
Convert this exported Glean Auto mode agent (`spec.yaml`, `instructions.md`, and any nested `skills/` or `subagents/` instructions) into a reusable Gemini Skill following the open `SKILL.md` standard.
1. Create clean YAML frontmatter with a lowercase kebab-case `name` (64 characters or fewer, no leading, trailing, or double hyphens) and an imperative `description` (1,024 characters or fewer) stating both when to use and when not to use the skill.
2. Replace Glean-specific search or tool names with live Gemini connectors (Google Workspace or Microsoft 365, plus Jira, Confluence, Salesforce, ServiceNow, Slack, or BigQuery where relevant; include a graceful fallback when a connector is not connected).
3. Keep all business rules, required inputs (`[[placeholder]]` fields), and output templates intact.
4. Add a mandatory Phase 2 human approval pause (where Gemini previews proposed documents or email drafts and waits for explicit sign-off) before any write action, and never send emails automatically.
5. Present the converted `SKILL.md` cleanly and offer to save it as an active Gemini Skill right now.
```

4. **Review, create, and verify:** Select **Preview** on Gemini's inline skill card to inspect every instruction (especially for peer-built agents so no unsafe directives slip in), then select **Save skill** (or **Create skill**). Wait **15 to 30 seconds** for Gemini's safety scan and save to complete before leaving the page.
   * **Manual creation option:** If you prefer manual setup, open **Customize > Skills > + Add skill > Create manually**, paste the skill name into **Name**, the description into **Description**, and only the Markdown body (without `---` YAML frontmatter) into **Instructions**, then select **Create**.
   * Open **Customize > Skills > Discover > Created by you** to confirm the Skill shows a checkmark (**Active**—select **Activate** if marked **Inactive**). Note that prompt-level Phase 2 pauses must always be backed by Gemini Admin Console **`Ask`** or **`Block`** tool policies as the real security boundary.
5. **Run a live dry-run test and export for your catalog:** Open a **New** task (or select **Use now** on the skill card) and run this copy-paste test:

```markdown
/qbr-account-briefing-builder Account: Cymbal Retail, Quarter: Q4. Use these synthetic workshop notes only (do not search live email): Q4 Central Enterprise revenue is $312,000.00 against a $380,000.00 target (-17.89%). Open escalation: Priority 1 checkout timeout opened 45 minutes ago (15-minute initial response SLA breached), owner Jordan Taylor, target fix Dec 15. Pause at Phase 2 before saving any document or creating an email draft.
```

Verify Gemini outputs the KPI table first, bolds `-17.89%`, and stops at Phase 2 without writing any files or drafts. Optionally select **More options (`...`) > Download** on your Skill card to see the portable `.zip` bundle you would publish to a read-only team **Skills Catalog**.

## Exercise 2: Convert a Glean Workflow mode JSON (20 minutes)

Glean **Workflow mode** agents export as a `.json` file containing triggers, steps, branches, loops, and tool bindings. Exporting a Workflow `.json` from Glean automatically strips embedded URLs and obfuscates owner and recipient email addresses, so plan a quick restoration review before converting:

1. **Export from Glean:** In Glean **Agent Builder**, open your **Workflow mode** agent and select **More options (`⋮`) > Export** to download its `.json` configuration.
   * **Practicing without Glean?** Use `starter_pack/migration_samples/glean_workflow_sample.json` (a simplified illustrative Customer Escalation Service-Level Agreement [SLA] Triage export with three required form inputs—`[[account_name]]`, `[[severity_level]]`, and `[[hours_open]]`—a conditional SLA branch, redacted URL and email placeholders, a draft outreach action, and a Wave 3 OpenAPI webhook action).
2. **Scrub secrets and restore redacted links:** Inspect the `.json` file on an IT-managed device using a manual review or an approved secret scanner. Remove any accidental tokens, private webhook URLs, or regulated data, and note where Glean stripped document links (`[STRIPPED_RUNBOOK_URL]`) or obfuscated recipient addresses (`[REDACTED_RECIPIENT_EMAIL]`) so you restore approved corporate links and recipients during conversion.
3. **Convert the workflow JSON into a Skill:** Open a **New** task in Gemini, attach `glean_workflow_sample.json` with **+ > Attach file** (do not bypass corporate DLP for confidential data—ask IT to allowlist your managed tenant URL, or for this synthetic workshop sample paste the scrubbed JSON text directly if local uploads are restricted), and send:

```markdown
Analyze this exported Glean Workflow mode JSON configuration and convert it into a production-ready Gemini Skill plus an "Admin follow-up required" table:
1. Extract every trigger (`INPUT_FORM` placeholders, `allowScheduledRuns`, or `CHAT_MESSAGE` parameters) and list them clearly as required Skill inputs—instruct Gemini to ask the user once for any missing required inputs before starting.
2. Translate every workflow step, conditional branch, and loop into numbered Skill phases. Use parallel research where independent lookups can run concurrently, and use exact code-based decimal arithmetic for all numeric SLA percentage checks.
3. Restore `[REDACTED_RECIPIENT_EMAIL]` to `escalation-desk@example.com` (workshop training address) and point `[STRIPPED_RUNBOOK_URL]` to `starter_pack/customer_escalation_sla_policy.pdf` (or pasted `customer_escalation_sla_policy.md`).
4. Map every Glean tool to its Gemini connector equivalent, and list any unsupported event trigger, webhook, or proprietary OpenAPI action (`OAUTH_ADMIN` or custom webhook) in an "Admin follow-up required" table instead of invoking it.
5. Wrap every write action (email draft, ticket update, channel post) inside a mandatory Phase 2 human approval pause—never send external messages automatically.
6. Output the finished `SKILL.md` and offer to save it as a reusable Gemini Skill.
```

4. **Review, save, and test the `>= 75%` decimal branch:** Inspect the generated Skill via **Preview**, verify the **"Admin follow-up required"** table flags `proprietary_incident_paging_webhook`, select **Save skill** (or **Create skill**), and wait **15 to 30 seconds** until it shows **Active** under **Customize > Skills**.

The following screenshot shows Gemini's converted skill package summary and inline **Save skill** card generated from `glean_workflow_sample.json`:

![Gemini inline Save skill card for customer-escalation-sla-triage generated from an exported Glean Workflow JSON](images/37_ui_glean_save_skill.png)

Then open a **New** task, attach `starter_pack/customer_escalation_sla_policy.pdf` (for this synthetic workshop sample only, paste `starter_pack/migration_samples/customer_escalation_sla_policy.md` if corporate DLP restricts local uploads; never bypass DLP for confidential documents), and run:

```markdown
/customer-escalation-sla-triage Account: Cymbal Retail, Severity: Priority 2, Business Hours Since Reported: 6.5. Use the attached or pasted Customer Escalation and SLA Policy (Priority 2 target resolution = one business day, or 8 business hours). Do not search live email; assume an active regional checkout slowdown affecting an Enterprise account with $312,000.00 in quarterly revenue. Pause at Phase 2 before creating any draft.
```

Confirm Gemini computes **`81.25%`** (`6.5 / 8 * 100`), triggers the **`ESCALATION REQUIRED`** branch (`>= 75%`), flags the Wave 3 webhook for IT instead of executing it, and stops at Phase 2 with zero stray drafts.
5. **Migrate recurring schedules safely:** For live multi-subscriber Glean workflows, disable scheduling on the Glean agent itself (so other subscribers do not keep receiving duplicate runs) rather than pausing only your own personal schedule. Then confirm **Settings > Personal > Timezone** in Gemini, open **New**, and send:

```markdown
Schedule `/customer-escalation-sla-triage` to run every Monday at 8:00 AM Eastern Time (America/New_York) across open Priority 1 and Priority 2 accounts, saving an unsent triage brief to my Google Drive or OneDrive. Never send emails automatically.
```

Remember three governance limits for unattended schedules: (1) never select sticky **`Always allow`** on write tools invoked by scheduled runs—keep irreversible external send tools set to **`Block`** in Gemini Admin Console; (2) on Track B (Microsoft 365), short Entra ID **Sign-in Frequency (SIF)** policies can expire refresh tokens and interrupt scheduled connector runs (see [Admin setup: Track B (Microsoft 365)](setup_gemini_track_b_m365.md)); and (3) single-owner Gemini Scheduled Tasks auto-pause after 14 days without an interactive Gemini session (resuming on next sign-in), so route mission-critical or team-wide unattended cron jobs to Wave 3 (ADK or Cloud Scheduler) so a three-week vacation never pauses operations.

## Exercise 3: Migrate Collections and plan coexistence (15 minutes)

Handle non-agent Glean knowledge assets and temporary coexistence cleanly using these three patterns:

1. **Move Glean Collections, Verified Answers, and legacy Apps to Projects and Notebook:**
   * **Inventory and audit permissions first:** Legacy Glean Apps now map to Glean Agents. For large deployments, export Collections (`/rest/api/v1/listcollections` and `getcollection`), Verified Answers (`/rest/api/v1/listanswers`), and Shortcuts (`/rest/api/v1/listshortcuts`). **Mandatory access-control check:** Glean Collections contain live cross-app links filtered per user by source permissions. Never upload local copies of mixed-permission documents into a shared Gemini Project or Notebook without verifying every recipient is authorized to read every file.
   * **Ongoing workspaces (Projects):** Create a Gemini **Project**, open its **Files** tab, paste standing rules via **Add files > Add text**, and link **Google Drive** or **Microsoft 365** files directly (avoiding stale local copies and DLP upload friction). *(Practicing without Glean? Paste `starter_pack/migration_samples/customer_escalation_sla_policy.md` into a test Project via **Add files > Add text**.)*
   * **Cited Q&A and synthesis (Gemini Notebook):** Select **1 more > Notebook** in Gemini's main navigation menu, create a Notebook, add approved local PDFs or Word `.docx` files, Google Drive files, web sources, or **Copied text** (note that direct Microsoft 365 picking is available in **Projects**, while **Gemini Notebook** uses local upload, Google Drive, web links, or Copied text), and run inline-cited Q&A or Studio outputs (**Audio Overview**, **Mind Map**, **Slide Deck**, **Quiz**, or **Reports**).
2. **Re-register external remote MCP servers ([IT Administrator]):** Register existing remote MCP servers centrally under **Gemini Admin Console > Library > Connectors > + Add MCP Server** (Preview) using **OAuth 2.0**, **Enable PKCE Support**, **Use HTTP Basic Authentication** unchecked, **Organization = Block**, **Access for new tools = Block**, and scoped **Workshop User Group** policies (you can also attach up to five reviewed `.zip` Skills, up to 500 KiB each, directly to the connector).
3. **Optional Wave 2 coexistence bridge via Glean MCP server ([IT Administrator]):**
   * **Pre-workshop sandbox validation caveat:** Validate Glean OAuth Server Static Client credentials, exact read-only scope names, PKCE handling, and `*-be.glean.com` endpoint URLs in a non-production IT sandbox before exposing a Wave 2 coexistence bridge to pilot users. Never configure a live Glean MCP bridge cold during a business-user workshop.
   * **Security fact check:** Glean blocks write tools inside *Glean Agents* exposed over MCP, **not** across all Glean MCP Server or Gateway tools (which support write actions governed by Glean's Write Action Approval setting). Enforce read-only controls on **both** platforms.
   * **Glean-side setup:** Enable Glean's OAuth server under **Glean Admin Console > Third-party access (OAuth) > Enable Glean OAuth Server** and create a **Static Client** registering Gemini's redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect` (store the Static Client Secret in your enterprise secret vault and schedule rotation or revocation at sunset). Audit **Glean LLM Redlists** first so restricted sources are never exposed inadvertently. Under **Glean Admin Console > Platform > Glean MCP servers > MCP servers**, create a dedicated transition server scoped **only to approved, non-regulated long-tail datasources** (exclude Google Workspace, Microsoft 365, and SaaS apps already connected directly in Gemini to prevent crawl-lagged stale permissions) with all write tools removed.
   * **Gemini-side setup:** Under **Gemini Admin Console > Library > Connectors > + Add MCP Server** (Preview), enter your dedicated Server URL `https://<instance>-be.glean.com/mcp/<dedicated_readonly_server_name>` (**never use `/mcp/default`**, which exposes broad default toolsets across connected datasources), select **OAuth 2.0** (matching Glean's OAuth 2.1 Authorization Code plus PKCE flow), enter your Static Client credentials, Authorization URL `https://<instance>-be.glean.com/oauth/authorize`, Token URL `https://<instance>-be.glean.com/oauth/token`, and minimal read scopes strictly restricted to **`MCP`, `SEARCH`, and `DOCUMENTS`** (omit `AGENTS` unless InfoSec explicitly audits every exposed Glean Agent). Check **Enable PKCE Support**, leave **Use HTTP Basic Authentication** unchecked, set **Organization = Block** and **Access for new tools = Block**, scope only to the Wave 2 transition group, and run **Refresh tools** to verify every enabled tool is strictly read-only.
   * **Coexistence governance and decommission checklist:** Assign a named executive owner and hard 30-, 60-, or 90-day sunset date (note dual-seat licensing cost and Global-only Preview terms); prohibit creating new permanent Scheduled Tasks or catalog Skills targeting the bridge; once priority built-in connectors cut over and trailing 14-day bridge usage drops to zero, run a seven-day tool-block deprecation test, delete the Custom MCP connector in Gemini Admin Console, revoke the Static OAuth Client and disable the server in Glean Admin Console, and archive audit logs.

## Review architectural shifts and boundaries

Align stakeholders before starting a large Glean migration by reviewing these five architectural differences (check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for current roadmap status):

| Area | Glean architecture | Gemini Enterprise architecture | Recommended Day 2 guidance |
| :--- | :--- | :--- | :--- |
| **Search, permissions, and redlists** | Pre-crawled Enterprise Knowledge Graph mirroring source Access Control Lists (ACLs), plus Glean Redlists and Custom Indexing API (`/api/index/v1/`) | Live API queries at runtime under each user's real-time source permissions (zero duplicate index or crawl lag; subject to live SaaS API rate limits) | Before cutover, replace Glean LLM Redlists with built-in Drive or SharePoint permissions, sensitivity labels, or DLP policies; catalog Custom Indexing API sources for Wave 2 or 3; port company acronyms into Memory or Projects |
| **Event and webhook triggers** | Supports Slack, Jira, webhook, and headless REST API (`/rest/api/v1/agents/runs`, `/runs/wait`, `/stream`) triggers | Interactive tasks and time-based **Scheduled Tasks** at GA; built-in event triggers and headless Agent2Agent (A2A) integrations are on the roadmap | Migrate Chat, Input Form, and Schedule agents in Wave 1; route event-driven webhooks to Cloud Run, ADK, Workspace Studio, or Microsoft Power Automate |
| **Custom OpenAPI Actions** | Direct OpenAPI import supporting `OAuth User`, shared `OAuth Admin`, and `None` auth modes | 65+ built-in connectors plus remote **Custom MCP** servers (Preview) using per-user OAuth | Replace standard SaaS actions with built-in connectors first; audit `OAuth Admin` actions early (end users without direct downstream rights receive `403` under per-user OAuth) and wrap proprietary APIs in Cloud Run MCP servers |
| **Skills Catalog and version control** | Admin-published central Agent Library | User-to-user `.zip` Skill sharing (**Download**, **Upload**, **Replace skill**) plus admin governance (**Library > Skills**: inspect, disable, delete); org-wide admin publishing is post-GA (subject to change) | Host version-tagged `.zip` and plain-text `SKILL.md` files in a read-only, maintainer-controlled Drive, SharePoint, or Git **Skills Catalog**; review embedded `scripts/` before publishing and use **Replace skill** for upgrades |
| **Unattended scheduling** | Multi-subscriber personal schedules per published Workflow agent | Single-owner cloud **Scheduled Tasks** (auto-pause after 14 days without interactive sign-in) | Disable scheduling on source Glean agents during cutover; route team-critical or monthly headless schedules to Wave 3 (ADK or Cloud Scheduler) |

**Day 2C cleanup:** Delete any temporary synthetic practice Skills created during Exercises 1 and 2 via **Customize > Skills > [Skill] > More options (`...`) > Delete** and delete any test schedule under **Scheduled** before leaving the workshop.

**Checkpoint:** You triaged active and seasonal agents into three waves (or practiced with the synthetic Glean samples), converted an Auto mode or Workflow mode export into an active Gemini Skill backed by Phase 2 approval gates, verified exact decimal branch math, flagged Wave 3 items for IT, and cleaned up temporary practice artifacts.
