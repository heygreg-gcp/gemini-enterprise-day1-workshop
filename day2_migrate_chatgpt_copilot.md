# Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot

**Audience:** Business power users, IT administrators, and solution architects moving Custom GPTs, OpenAI Plugins, ChatGPT Projects, or Microsoft 365 Copilot declarative agents into Gemini  
**Duration:** 45 to 60 minutes (run Part 1 for ChatGPT Enterprise, Part 2 for Microsoft 365 Copilot, or both tracks in one 60-minute clinic)  
**Prerequisite:** Completed [Admin setup and prerequisites](setup_gemini.md) and Day 1 Core Labs 1 through 5 (active Google Workspace or Microsoft 365 base connector, or synthetic fallback samples)  
**Last updated:** December 14, 2026

> **Source-platform flexibility caveat:** OpenAI and Microsoft update export paths, Custom GPT and Plugin screens, and Microsoft 365 Agents Toolkit manifest schemas frequently. Verify exact menu labels against one single live export **48 hours before a customer migration clinic**, and use `starter_pack/migration_samples/` (`chatgpt_custom_gpt_sample.md` and `m365_copilot_declarative_agent_sample.json`) for predictable hands-on training.

Teams adopting Gemini Enterprise rarely start from an empty slate. Many already rely on **ChatGPT Enterprise** (Custom Instructions, Memory, Custom GPTs or OpenAI Plugins, and Projects) or **Microsoft 365 Copilot** (declarative agents defined in `declarativeAgent.json`, SharePoint agents, and Copilot Studio topics). This guide moves high-value prompts, memories, and workflows into governed **Gemini Skills**, **Projects**, and **Memory** without forcing Microsoft 365 organizations to move their underlying files out of OneDrive or SharePoint.

## Apply four guardrails before migrating

Follow these four controls across both ChatGPT Enterprise and Microsoft 365 Copilot migrations:

1. **Triage active workflows first:** Audit the last 90 days of usage plus seasonal (quarterly or annual) workflows so you migrate proven assets and retire dormant prototypes.
2. **Scrub exports on an IT-managed device:** Remove credentials, private API keys, customer personal data, and regulated records before moving text into a December 2026 Global pilot tenant.
3. **Keep Microsoft 365 data where it lives:** Gemini connects directly to Outlook, Calendar, OneDrive, SharePoint, and Teams via its built-in Microsoft 365 connector, so migrating from Microsoft 365 Copilot requires zero file migration off SharePoint or OneDrive.
4. **Enforce admin approval gates:** Replace implicit or client-side action rules with Gemini Admin Console tool policies (**Organization = Block** and **Access for new tools = Block** first, then scoped **Allow** or **Ask** rules for your **Workshop User Group**).

## Part 1: Migrate from ChatGPT Enterprise (25 to 30 minutes)

OpenAI sunset legacy **Custom GPTs** across plans in late 2026 (with limited Enterprise extensions into early 2027) and transitioned them into **Plugins**, while ChatGPT Enterprise **Projects** remain locked inside workspace boundaries. Use this mapping to move durable value cleanly into Gemini:

| ChatGPT Enterprise concept | Gemini Enterprise equivalent | Key migration step |
| :--- | :--- | :--- |
| **Memory and Custom Instructions** | **Customize > Memory** (`Import with Gemini`) | Standard `Export Data` (`conversations.json`) omits dynamic Memory; extract preferences explicitly via prompt, scrub, and import |
| **Custom GPTs and OpenAI Plugins** | **Customize > Skills** (`SKILL.md` plus optional scripts) | Convert instructions and conversation starters into a kebab-case Gemini Skill with a Phase 2 human approval gate |
| **Uploaded GPT Knowledge files** | **Projects** (`Files`) or connected Drive and OneDrive | Attach approved reference files to a Gemini Project or point the Skill directly at live Drive or SharePoint folders |
| **ChatGPT Projects** | **Projects** (living instructions plus connected files) | Compile a handoff packet (instructions plus file inventory) and rebuild in Gemini **Projects > +** |
| **Custom OpenAPI Actions** | 65+ built-in Gemini connectors or **Custom MCP** (Preview) | Replace standard SaaS actions with built-in connectors; hand proprietary APIs to IT for OAuth 2.0 plus Proof Key for Code Exchange (PKCE) Model Context Protocol (MCP) registration |

### Exercise 1: Port ChatGPT Memory and a Custom GPT into Gemini (20 minutes)

Practice with a live ChatGPT Enterprise account or with `starter_pack/migration_samples/chatgpt_custom_gpt_sample.md`:

1. **Extract ChatGPT Memory explicitly (avoid the `Export Data` gap):** Standard ChatGPT data exports deliver raw chat logs (`conversations.json`) without dynamic Memory or Custom Instructions. If migrating a live account, open a new ChatGPT conversation and run:

```markdown
List everything you remember about my role, working hours, formatting rules, and active projects, plus my Custom Instructions verbatim. Flag any accidental API keys, tokens, or outdated personal notes so I can delete them. Output everything in one Markdown code block.
```

   * **Practicing without ChatGPT?** Open `starter_pack/migration_samples/chatgpt_custom_gpt_sample.md`.
2. **Scrub before importing:** Delete every `[SCRUB DRILL]` entry (the decoy `sk-proj-DEMO-FAKE-000000` token and outdated 2024 hotel note) before moving Part A into **Customize > Memory > Import with Gemini**.
3. **Convert Part B (Custom GPT or Plugin) into a Gemini Skill:** Open a **New** task in Gemini, paste your scrubbed Custom GPT instructions (or `chatgpt_custom_gpt_sample.md` Part B), and send:

```markdown
Convert this exported ChatGPT Enterprise Custom GPT configuration into a reusable Gemini Skill following the open `SKILL.md` standard (`cymbal-renewal-risk-analyst`):
1. Create clean YAML frontmatter with a lowercase kebab-case `name` (64 characters or fewer) and an imperative `description` (1,024 characters or fewer) stating when to use and when not to use the skill.
2. Map uploaded Knowledge files (`q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf`) to live connected Google Drive or Microsoft 365 files, with a fallback to attached or pasted files when connectors are off.
3. Require exact code-based arithmetic for every dollar and percentage variance calculation, leading with a compact summary table and bolding shortfalls worse than -10.00%.
4. List any external OpenAPI Action (`POST https://crm-sync.example.com/...`) in an "Admin follow-up required" table rather than embedding credentials or invoking it directly.
5. Add a mandatory Phase 2 human approval pause before creating any document, spreadsheet update, or unsent email draft, and never send external emails automatically.
```

4. **Review, save, and test:** Select **Preview** on Gemini's inline skill card, confirm zero credentials or external write actions slipped in, select **Save skill** (or **Create skill**), and wait **15 to 30 seconds**. Invoke `/cymbal-renewal-risk-analyst` in a **New** task with `starter_pack/variance_sample.xlsx` (or pasted `variance_sample.csv`) and confirm Gemini calculates `-$141,000.00` total shortfall, bolds `-17.89%`, and pauses cleanly at Phase 2.

## Part 2: Migrate from Microsoft 365 Copilot (25 to 30 minutes)

Microsoft 365 Copilot **declarative agents** define behavior in JSON manifests (`declarativeAgent.json` inside an M365 Agents Toolkit app package), while SharePoint agents ground on specific sites and Copilot Studio orchestrates multi-step topics. Use this mapping to migrate into Gemini while keeping your Microsoft 365 tenant intact:

| Microsoft 365 Copilot concept | Gemini Enterprise equivalent | Key migration step |
| :--- | :--- | :--- |
| **Declarative agent (`declarativeAgent.json`)** | **Customize > Skills** (`SKILL.md`) | Convert `name`, `description`, `instructions`, and `conversation_starters` into a Gemini Skill |
| **`OneDriveAndSharePoint` and `TeamsAndOutlook` capabilities** | Built-in **Microsoft 365 unified connector** | Enable Microsoft 365 in Gemini Admin Console (zero data migration); replicate `items_by_url` scope with Gemini Admin **Site URL Filter** or **Path Filter** |
| **SharePoint document Q&A agents** | **Projects** or **Gemini Notebook** | Link curated SharePoint or OneDrive documents inside a Project for living workflows or Gemini Notebook for cited research |
| **`GraphConnectors` and OpenAPI `actions`** | 65+ built-in Gemini connectors or **Custom MCP** (Preview) | Replace standard SaaS actions (Jira, ServiceNow, Salesforce) with built-in connectors; wrap proprietary ERP or line-of-business APIs as remote OAuth 2.0 MCP servers |
| **Complex Copilot Studio Power Automate or Dynamics flows** | **Wave 3** (Cloud Run MCP or Agent Development Kit [ADK]) | Keep deterministic multi-system transactional flows running until IT wraps or ports them in Wave 3 |

### Exercise 2: Convert a Copilot `declarativeAgent.json` into a Gemini Skill (20 minutes)

Practice with your own exported `declarativeAgent.json` (from Microsoft 365 Agents Toolkit or Copilot Studio package export) or with `starter_pack/migration_samples/m365_copilot_declarative_agent_sample.json`:

1. **Inspect and scrub the manifest:** Open `declarativeAgent.json` (or `starter_pack/migration_samples/m365_copilot_declarative_agent_sample.json`) on an IT-managed device and verify zero client secrets, internal tenant IDs, or private webhook keys appear.
2. **Convert inside Gemini:** Open a **New** task in Gemini, attach or paste `m365_copilot_declarative_agent_sample.json`, and send:

```markdown
Convert this exported Microsoft 365 Copilot declarative agent manifest (`declarativeAgent.json`) into a reusable Gemini Skill (`cymbal-store-ops-incident-assistant`) plus an "Admin follow-up required" table:
1. Convert `name`, `description`, `instructions`, and `conversation_starters` into clean `SKILL.md` YAML frontmatter and numbered instructions.
2. Map `OneDriveAndSharePoint`, `TeamsAndOutlook`, and `WebSearch` to Gemini's built-in Microsoft 365 connector and Web Search, including a clear fallback when Microsoft 365 is not connected.
3. Require exact code-based decimal arithmetic for elapsed SLA percentages (`elapsed_hours / sla_limit_hours * 100`), leading with a summary table and bolding any incident at or above 75.00%.
4. List `items_by_url` site scoping (`Site URL Filter` in Gemini Admin Console) and the custom OpenAPI action (`cymbal_erp_incident_bridge`) in the "Admin follow-up required" table for Wave 3 IT review rather than executing external writes.
5. Enforce a mandatory Phase 2 human approval pause before saving a Word document, posting to Teams, or creating an Outlook email draft—never send external emails automatically.
```

3. **Review, save, and verify:** Inspect the generated `SKILL.md` and **Admin follow-up required** table, select **Save skill** (or **Create skill**), wait **15 to 30 seconds**, and run a live test in a **New** task:

```markdown
/cymbal-store-ops-incident-assistant Evaluate an open Priority 2 store checkout incident at 6.5 hours elapsed using our Cymbal Retail SLA policy (Priority 2 resolution limit: 8 hours). Pause at Phase 2 before creating any Word document, Teams post, or Outlook draft.
```

Verify Gemini calculates **`81.25%`** SLA burn in bold, flags the incident for escalation, notes that `cymbal_erp_incident_bridge` requires Wave 3 IT onboarding, and stops cleanly at Phase 2 with zero writes.

## Verify and clean up your workspace (five minutes)

Complete these cleanup checks after your Day 2D practice session:

1. **Clean up synthetic Skills:** Open **Customize > Skills > Discover > Created by you** and delete any synthetic practice Skills (`cymbal-renewal-risk-analyst` or `cymbal-store-ops-incident-assistant`) you do not plan to keep.
2. **Clean up synthetic Memory entries:** If you practiced importing Part A of `chatgpt_custom_gpt_sample.md` into your real corporate account, open **Customize > Memory > Memory logs** and delete only the synthetic `Cymbal Retail` lines (never select **Reset**).
3. **Publish approved team Skills:** Have workflow owners export vetted production Skills via **More options (`...`) > Download** and place the `.zip` archive (or plain-text `SKILL.md`) in your IT-managed, read-only Drive, SharePoint, or Git **Skills Catalog**.
