# Day 2B: Migrate from Claude to Gemini

**Audience:** Existing Claude users, business power users, and technical leads moving everyday work into Gemini Enterprise  
**Duration:** 25 to 40 minutes (core migration takes 20 to 25 minutes; optional artifacts and schedules add 10 minutes)  
**Prerequisite:** Completed Day 1 sign-in with **Customize > Memory > Control** turned **On** and IT-enabled Skills under **Configurations > General > Skills** (practicing without a live Claude account? Use the synthetic samples in `starter_pack/migration_samples/`)  
**Last updated:** December 29, 2026

Teams moving from Claude do not have to rebuild their instructions, projects, custom skills, or interactive artifacts. Exporting changes nothing in Claude, so your existing chats, projects, and settings remain intact as a reference until you pause duplicate schedules.

**Note (pilot scope and no coding required):** As of December 9, 2026, general availability (GA) runs on Global data residency for non-regulated workloads; check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) before scheduling regulated or regional-residency migrations. You do not need coding skills for this lab—Gemini writes the structured formatting labels for you. On Windows, open the context menu on `.md` or `.html` sample files and select **Open with > Notepad** (on Mac, use **TextEdit**) to view and copy text cleanly.

**Source-platform caveat (Claude UI and export flexibility):** Exact menu labels, export permissions, and file-creation toggles vary across Claude plans (Pro, Team, Enterprise, and Desktop) and organization policies. Because Gemini reads your exported notes by meaning rather than requiring a rigid file template, you can upload your real export as-is—or fall back to copying plain-text instructions directly from Claude settings—even if field names differ from the synthetic samples in `starter_pack/migration_samples/`. For live workshops, ask one volunteer user to verify export access 48 hours ahead of time and keep the synthetic samples ready as a fallback.

> **[IT Administrator note] Third-party model governance and billing (Claude on Google Cloud):** Business users do not need to configure these settings—your IT administrator manages them centrally. Third-party models are **default off** across all tenants—regardless of release channel—and stay off until an administrator enables them under **Gemini Admin Console > Configurations > General > Third-party and partner models**. Usage of **Claude Opus 5.5** and **Claude Sonnet 5.5** is excluded from pooled Gemini Enterprise subscription seat quota. Subscription customers must turn on **Pay-as-you-go Usage Above Quota** on the **Usage & spend** page (and set a **Project monthly spend limit** first); usage is billed separately at published third-party pricing. Third-party models carry distinct partner terms, service-level agreement (SLA) scopes, and compliance or residency boundaries compared to Gemini 4—obtain InfoSec, Privacy, Legal, and Procurement approval before enabling them.

![Gemini Admin Console Third-party and partner models settings](images/24_gac_configurations_3p_models.png)

## Map Claude features to Gemini

Both Claude and Gemini support the open Agent Skills specification (`agentskills.io`), which uses a short label block at the top of `SKILL.md` (YAML frontmatter) followed by plain Markdown instructions. Use the following table to place each Claude asset in the right Gemini layer rather than dumping everything into Memory:

| What you have in Claude | Where it goes in Gemini | Best-practice migration method |
| :--- | :--- | :--- |
| **Memories and personal preferences** (role, tone, formatting rules) | **Customize > Memory** | Export durable rules into `exported-memories.md`, scrub secrets, and import via **Customize > Memory > Import with Gemini** |
| **Claude Projects** (standing instructions, files, key decisions) | **Projects** | Copy Project instructions or export `project-export.md`, create a Gemini Project, attach or connect reference files, and update connector names |
| **Custom skills** (`SKILL.md` bundles created by you or your team) | **Customize > Skills** | Inspect `SKILL.md` and helper scripts, package each custom skill as `<skill-name>.zip` (skip built-in doc skills), and select **+ Add skill > Upload** |
| **Claude Artifacts** (interactive dashboards, calculators, diagrams) | **Canvas** live preview or editable Office and Workspace files | Export self-contained HTML or raw source and prompt Gemini to rebuild and connect to live tools |
| **Scheduled Tasks** (Claude Desktop Cowork or Claude Code Routines) | **Scheduled** (cloud execution) | Copy prompt and cadence, **pause** in Claude first (do not delete yet), and verify one live preview in Gemini **Scheduled** |
| **Custom Connectors and Model Context Protocol (MCP) servers [IT Administrator]** | Gemini Admin Console **Library > Connectors** | IT admin registers remote HTTPS connectors via **+ Add MCP Server** (OAuth 2.0 plus Proof Key for Code Exchange [PKCE]); local desktop connectors map to built-in connectors or IT-hosted remote MCP |
| **Opt-in Claude reasoning** | Model selector (**Auto** menu) | When enabled by IT, switch between **Auto**, **Gemini 4**, and opt-in **Claude Opus 5.5** or **Claude Sonnet 5.5**—then switch back to **Auto** afterward |

## Apply four migration guardrails before exporting

Apply these practices before moving content out of Claude to keep your Gemini workspace fast, compliant, and clean:

1. **Keep Memory lean and move procedures to Skills:** Store only concise identity, role, and formatting preferences in **Memory**. Move long checklists and multi-step workflows out of Memory or `CLAUDE.md` into **Skills**, which load only when relevant.
2. **Skip Claude's built-in document skills:** Do not export Claude's default `docx`, `pptx`, `xlsx`, or `pdf` skills. Gemini creates Google Workspace files, Word `.docx`, Excel `.xlsx`, PowerPoint `.pptx`, PDFs, and interactive HTML Canvas dashboards out of the box.
3. **Scrub secrets first and follow corporate data loss prevention (DLP) policies:** Inspect every exported file and `.zip` archive (including any embedded helper scripts) on an encrypted, IT-managed corporate device before pasting or uploading to Gemini. Secrets typed into a prompt still enter task transcripts and logs, so remove API keys, OAuth tokens, passwords, private URLs, and regulated data beforehand. Never store exports on personal devices or consumer cloud storage, delete local staging files after migration, and **never bypass corporate DLP controls** for confidential data. If your browser restricts local file uploads by policy, ask IT to allowlist your managed Gemini tenant URL, stage approved files in an IT-sanctioned Drive or SharePoint folder, or obtain InfoSec sign-off before pasting non-confidential or synthetic `starter_pack/` text.
4. **Use bulk account data export only for offline archival audits:** For active items, Steps 1 and 2 take 10 minutes and produce clean Markdown. For large offline audits (10 or more archived projects):
   * **Individual Claude accounts:** Use **Settings > Privacy > Export data** (delivers an emailed link that expires in 24 hours; includes `memories.json`, `projects.json`, and `conversations.json`, but excludes uploaded PDFs, spreadsheets, and Office files).
   * **Claude Enterprise accounts:** End users cannot self-serve bulk exports. A **Primary Owner** or Privacy administrator runs **Organization settings > Data and privacy > Export Data** (or the Enterprise Compliance API) with IT approval. Never upload raw `conversations.json` transcripts into Gemini Memory, and securely delete the local archive immediately after extracting active rules.

## Before you begin (two minutes)

Complete these three checks before starting Step 1:

1. Sign in to Claude (web or desktop) if you are migrating a live account—skip Claude sign-in if you are using `starter_pack/migration_samples/`. In a clean work browser profile, sign in to Gemini on the web using your company sign-in URL (`/cid/` or Workforce Identity Federation [WIF]).
2. Send a quick `Hello` in a **New** Gemini task and wait a few seconds for a reply so your personal cloud workspace initializes.
3. Open **Customize > Memory > Control** in the left navigation menu and confirm **Memory** is toggled **On** (if grayed out, notify your facilitator or IT administrator).

## Step 1: Migrate Memories and preferences (five minutes)

Export standing personal preferences from Claude, inspect and scrub them, and import them using Gemini's built-in **Import with Gemini** flow:

1. **Export from Claude:** Claude separates standing preferences (**Settings > General > Instructions for Claude**) from dynamic memory (**Settings > Memory**), and keeps Project Memory isolated per Project (handled in Step 2). You can copy those boxes directly, or open a **New chat** in Claude outside any Project and send:

```markdown
Export all of my stored memories, profile preferences, and standing instructions verbatim so I can move them to another AI assistant. Flag any API keys, tokens, or passwords so I can delete them. Organize into five sections:
1. Instructions (tone, format, "always do" and "never do" rules)
2. Identity (name, location, languages, working hours)
3. Career (role, team, company, core responsibilities)
4. Projects (one concise line per active project with goal and key decisions)
5. Preferences (working style and daily productivity tools)

Output everything in a single Markdown code block (use four backticks if any rule contains triple backticks, and save as exported-memories.md if file creation is enabled).
```

2. **Review and scrub before importing:** Copy the output (or open `starter_pack/migration_samples/claude_exported_memories_sample.md` if practicing without Claude). Delete every `[SCRUB DRILL]` item—any decoy credential, outdated 2024 project note, and misplaced multi-step checklist that belongs in a Skill—before pasting or uploading.
3. **Import using Gemini's built-in Memory importer:** In Gemini, open **Customize > Memory** and select **Import with Gemini** (top right). Gemini opens a pre-filled migration prompt with an **Attach your exported memories (.md, .txt)** button that explicitly avoids storing secrets and asks before changing existing memory:
   * Select **Attach your exported memories (.md, .txt)** and attach your scrubbed `exported-memories.md` file (or, if practicing with IT-approved synthetic text where local uploads are restricted, paste the scrubbed text directly below Gemini's pre-filled prompt).
   * Send the prompt, review Gemini's proposed memory list, and confirm any conflict questions.
   * **Cloud storage option:** You can also place the scrubbed file in an IT-approved Google Drive or OneDrive folder (when connected) and ask Gemini to read it from there.
4. **Verify immediately (expected result check):** Open **Customize > Memory > Memory logs** right away to confirm your durable role, formatting, and preference rules appear cleanly, and confirm the decoy API key, outdated 2024 hotel note, and misplaced checklist were **not** saved.
   * **Note:** If you practiced with `claude_exported_memories_sample.md` (`Jordan Taylor` and `Cymbal Retail`) on your real corporate Gemini account, remember to delete those synthetic entries from **Memory logs** during Step 6 cleanup (never select **Reset**).

The following screenshot shows Gemini's built-in **Import with Gemini** prompt bar with the **Attach your exported memories (.md, .txt)** selector:

![Gemini Import with Gemini screen showing the Attach your exported memories button and pre-filled safety prompt](images/34_ui_import_memories.png)

## Step 2: Migrate Claude Projects (five minutes)

Repeat these steps for each active Claude Project you want to move into Gemini:

1. **Export Project instructions and files:**
   * **Practicing without Claude?** Open `starter_pack/migration_samples/claude_project_export_sample.md` and proceed directly to sub-step 3.
   * **From a live Claude Project:** Copy your **Project Instructions** directly from the Project panel for 100% accuracy. To capture standing decisions from recent threads, run the following prompt inside your most recent active Project chat (or a new chat if Project Memory is on; note that Claude Projects has no built-in file Download button and large Projects in search mode may omit files from lists, so gather original PDFs and spreadsheets from Drive, SharePoint, or Git):

```markdown
Summarize this Project so I can recreate it in Gemini. Include:
1. Project name and short description
2. Standing constraints, key decisions, and current goals
3. A list of reference documents we rely on and what each file is used for

Output everything in a single Markdown code block (save as project-export.md if file creation is enabled).
```

2. **Scrub before uploading:** Inspect `project-export.md` and every reference document to remove credentials, personal data, or regulated records before moving them into a Global pilot Project.
3. **Create the Gemini Project:** In Gemini's left sidebar, select **Projects > +** (**New project**), enter the matching name under **Name your project**, and select **Create project**.
4. **Add instructions and reference files:** Select the **Files** tab inside your new Project, then select the folder (**Add files**) button to choose your source:
   * **Google Workspace:** Choose **Google Drive** (or **Upload files** if permitted) to attach `project-export.md` and reference docs, or choose **Add text**, paste standing instructions into **Notes**, and select the **Add text** confirmation button at the bottom of the dialog.
   * **Microsoft 365 (or restricted local uploads):** Choose **Add text**, paste the scrubbed instructions from `project-export.md` into **Notes**, and select the **Add text** confirmation button at the bottom of the dialog. Choose **Microsoft 365** under **Add files** (or keep active PDFs and spreadsheets in an approved OneDrive or SharePoint folder) so Gemini reads them live via your connected Microsoft 365 connector.

The following screenshot shows the **Files** tab inside a Gemini Project with the **Add files** options (**Upload files**, **Google Drive**, **Microsoft 365**, and **Add text**):

![Gemini Project Files tab showing the Add files dropdown with Upload files, Google Drive, Microsoft 365, and Add text](images/35_ui_project_add_files.png)
5. **Re-map stale connector names:** Switch to the **Tasks** tab inside the new Gemini Project and send:

```markdown
I am migrating this Project from Claude. Review my Project instructions and reference files (or connected OneDrive or Google Drive files), summarize the goal and standing rules, and flag any outdated Claude connector wording so I can update the Project instructions cleanly.
```

Update any outdated phrases (such as "Claude Google Drive integration") directly in your saved Project instructions so future tasks use your live Workspace or Microsoft 365 connectors.

## Step 3: Migrate custom skills (5 to 10 minutes)

Custom skills follow `agentskills.io` naming rules: lowercase letters, digits, and single hyphens only (`kebab-case`, up to 64 characters, no leading, trailing, or double hyphens `--`), plus a non-empty `description` up to 1,024 characters stating when to use—and when not to use—the skill.

1. **Export custom skills from Claude:**
   * **Practicing without Claude?** Use `starter_pack/migration_samples/claude_custom_skill_sample.zip` (or view the plain-text `starter_pack/migration_samples/claude_custom_skill_sample/SKILL.md` for manual creation) and skip to sub-step 2.
   * **From a live Claude account:** Packaging `.zip` downloads in chat requires **Code execution and file creation** turned **On** in Claude (**Settings > Capabilities** for individuals, or **Organization settings > Plugins & skills > Policy** for Enterprise). If disabled, copy your local skill folders directly from `~/.claude/skills/` or `.claude/skills/` and zip the folder contents (excluding macOS `.DS_Store` and `__MACOSX`). Otherwise, open a **New chat** in Claude and send:

```markdown
List every custom skill created by me or my team (skip built-in document skills such as docx, pptx, xlsx, and pdf).

For each custom skill:
1. Read its SKILL.md and helper files (scripts, references, templates).
2. Verify valid YAML frontmatter: lowercase kebab-case `name` (64 chars max, no leading, trailing, or double hyphens) and imperative `description` (1,024 chars max, including when not to use). Strip Claude-only frontmatter fields (`allowed-tools`, `context`, `hooks`, `model`, `agent`) and hardcoded `/mnt/skills/` paths.
3. Flag any plaintext credentials or private URLs so I can remove them.
4. Package each custom skill into `<skill-name>.zip` with `SKILL.md` at the archive root (no nested double folder, no `.DS_Store` or `__MACOSX`).
```

2. **Inspect archive contents before uploading:** Review `SKILL.md` and every file inside `scripts/` to confirm zero secrets, valid frontmatter, and safe instructions. If you edit any file and re-zip the skill, **Windows users: open the skill folder, select all files INSIDE the folder with `Ctrl+A`, and choose Compress to ZIP file—never compress the outer folder**, or `SKILL.md` ends up nested one folder too deep and fails upload.
3. **Install into Gemini:** Open **Customize > Skills** and choose one IT-approved method:
   * **Upload `.zip`, `SKILL.md`, or folder:** Select **+ Add skill > Upload**, choose **files** or **folder** (Gemini accepts `.zip` archives, standalone `SKILL.md` files, or a skill folder), and select **Continue** (you can attach additional helper files in the next step). Wait **15 to 30 seconds** for Gemini's automated safety scan and save to finish before leaving the page.
   * **Manual creation (when local file uploads are restricted or editing plain text):** Select **+ Add skill > Create manually**, enter **Name**, **Description**, and Markdown **Instructions** (paste only the Markdown body—omit the `---` YAML header block), use **Add files** if permitted for helper scripts, and select **Create**.
   * **Troubleshooting tip:** If the automated safety scan rejects a `.zip`, verify `SKILL.md` sits at the root (not nested two folders deep), check YAML frontmatter syntax, and remove unsupported binaries or obfuscated code.

The following screenshot shows Gemini's **Upload a skill** modal highlighting `.zip`, `.md`, and folder support plus the `SKILL.md` naming rules:

![Gemini Upload a skill modal showing ZIP or MD file and folder upload options and kebab-case SKILL.md requirements](images/36_ui_upload_skill_modal.png)
4. **Verify and activate:** Open the skill card under **Customize > Skills > Discover > Created by you** (or **Installed**), inspect its **Files** tab, confirm it shows a checkmark (**Active**—select **Activate** if marked **Inactive**), and select **Use now** (or type `/<skill-name>` in a **New** task) to verify it runs cleanly.
5. **Share and govern team Skills:** Share approved Skills user-to-user via **More options (`...`) > Download** and **+ Add skill > Upload** (or share plain-text `SKILL.md` files in an IT-managed, read-only Drive, SharePoint, or Git **Skills Catalog**). Because user-uploaded copies are independent, updating a team Skill requires owners to run **More options (`...`) > Replace skill** (and admins can audit, disable, or delete copies in **Gemini Admin Console > Library > Skills**). Gemini's automated scan checks archive safety and malware, while customer IT still owns code review of custom `scripts/` and never allows untrusted external `.zip` uploads.

## Step 4: Migrate Claude Artifacts (optional, five minutes)

Interactive Claude Artifacts become live **Canvas** web apps or editable Office and Workspace documents in Gemini:

1. **Export or open your Artifact source:**
   * **Practicing without Claude?** Open `starter_pack/migration_samples/claude_artifact_sample.html` by opening the context menu and choosing **Open with > Notepad** on Windows (or **TextEdit** on Mac)—do not open `.html` files directly in your default web browser, which displays a rendered page instead of the source text—then skip to sub-step 2.
   * **From a live Claude Artifact:** Simple HTML, SVG, or Mermaid (`.mmd`) artifacts export directly via **Download**. Note that interactive Claude React (`.jsx` or `.tsx`) artifacts often call Claude-only `window.storage` tools or external web script links that fail outside Claude; copying the raw source code and letting Gemini rebuild it cleanly is more reliable than asking Claude to bundle dependencies.
2. **Recreate in Gemini Canvas:** Open a **New** task (or your migrated Project), attach or paste the Artifact source, and send:

```markdown
Recreate this Claude artifact as a self-contained interactive HTML web app [or replace with: editable Word .docx, Google Doc, or PowerPoint .pptx] with zero external web script links so it renders cleanly in Gemini Canvas. Replace any Claude-only `window.storage` calls with browser `localStorage` or in-memory state, and preserve all interactive controls and formatting.
```

3. **Verify the live preview (expected result check):** Select **Open** on Gemini's finished HTML deliverable card to preview the interactive app side-by-side in **Canvas**, and test its buttons, sliders, or filters to confirm everything updates smoothly.

## Step 5: Migrate schedules and MCP servers (optional, five minutes)

Move recurring automations and custom MCP connections cleanly without duplicate notifications:

1. **Locate and pause source schedules in Claude first:**
   * **Practicing without Claude?** Open `starter_pack/migration_samples/claude_scheduled_task_sample.md` and proceed to sub-step 2.
   * **From a live Claude environment:** Standard `claude.ai` web chat does not have a **Scheduled** tab; check **Claude Desktop (Cowork) > Scheduled** (move any referenced local files to Drive or OneDrive first) or **Claude Code Routines** (`claude.ai/code/routines`). Copy the prompt and cadence, then **pause** the schedule in Claude—do **not** delete it until Gemini passes at least one live preview run.
2. **Recreate in Gemini Scheduled:** Confirm your time zone under **Settings > Personal > Timezone**, open **New**, and send:

```markdown
Schedule this recurring task to run every [day, time, and time zone such as Monday at 8:00 AM Eastern Time (America/New_York)]:

[Paste your copied task prompt here; specify saving outputs to Google Drive or OneDrive and creating unsent drafts only]
```

3. **Verify and understand unattended limits:** Open **Scheduled** in the left sidebar to confirm the task is **Active**, inspect its **Plan**, and run one immediate test.
   * **Note:** Unattended Scheduled Tasks run while you are away and cannot pause for interactive approval cards, so scope scheduled runs strictly to read-only summaries and unsent drafts. Unattended tasks also auto-pause if you do not open an interactive Gemini session for 14 days (resuming on next sign-in); route monthly or mission-critical headless cron jobs to Cloud Scheduler or Agent Development Kit (ADK).
4. **Migrate MCP servers ([IT Administrator] step—business users: skip sub-step 4 and hand any MCP server URLs to IT):** Never paste API keys or config secrets into chat. Split Claude MCP configurations into two buckets:
   * **Remote HTTPS Claude Custom Connectors:** Hand the server URL to your Gemini Administrator to register centrally under **Gemini Admin Console > Library > Connectors > + Add MCP Server** using OAuth 2.0 with **Enable PKCE Support**, **Use HTTP Basic Authentication** unchecked, deny-by-default tool policies (`Organization = Block`, `Access for new tools = Block`), and optional reviewed connector Skills (`.zip`, up to 500 KiB, up to five Skills).
   * **Local `stdio` servers (`claude_desktop_config.json` and `.mcp.json`):** Local `npx`, `uvx`, `node`, or `python` subprocesses have no HTTPS URL and cannot register directly in Gemini Admin Console. Replace them with built-in Gemini connectors where available, or host proprietary integrations as remote Streamable HTTP MCP services (for example, on Cloud Run) behind OAuth 2.0 plus PKCE.

## Plan for Claude Plugins, Cowork, and advanced surfaces

Beyond Memories, Projects, individual Skills, and Artifacts, enterprise Claude deployments often rely on bundled Role Plugins, desktop Cowork folders, in-app extensions, and Claude Code developer hooks. Use the following parity matrix to set honest expectations and route each workload to the right Gemini Enterprise surface (check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for current roadmap status):

| Sticky Claude capability | GA status in Gemini Enterprise | Recommended Day 2 migration path |
| :--- | :--- | :--- |
| **Role Plugins and private Git marketplaces** (`.claude-plugin/plugin.json` bundling `skills/`, `commands/`, `subagents/`, and `mcpServers`) | **Customize > Plugins** offers first-party and partner bundles (Agent Plugins 1.0.0), but Gemini web does not support single-step import of Claude plugin repositories yet | Unbundle into three pieces: move `skills/` and `commands/` into a read-only team **Skills Catalog**, register remote `mcpServers` via **+ Add MCP Server** (attaching up to five reviewed `.zip` Skills directly to the connector), and turn `subagents/` into multi-phase Skill instructions for parallel helper tasks |
| **Shared Team Projects (Claude Enterprise)** | Personal Projects are live at GA; **multiplayer Projects with shared memory** are on the roadmap | Share a Drive or SharePoint folder for living reference docs and distribute standard instructions through your team **Skills Catalog** until multiplayer Projects arrive |
| **Claude Desktop Cowork + `.mcpb` bundles** (local filesystem and desktop software automation) | Cloud-only (web and mobile) at GA; check release notes for **Gemini desktop app** availability | Move active working folders into synced Google Drive or OneDrive (gaining 24/7 cloud execution when laptops sleep plus central audit logs), and host essential local tools as Cloud Run remote MCP servers |
| **Claude for Excel, PowerPoint, Word, and Outlook** (Office sidebar add-ins) | Gemini creates and edits `.xlsx`, `.pptx`, `.docx`, Sheets, Slides, and Docs from the web agent (and Workspace users have Gemini in Workspace), with no desktop Microsoft Office sidebar add-in | Shift multi-file synthesis, deck building, and workbook generation to Gemini web Tasks connected to Microsoft 365, keeping final cell-by-cell formatting in desktop Office |
| **Claude in Chrome** (live browser DOM and form clicking) | **Browser use** is on the roadmap | Wait for Browser use for legacy portals without APIs, or expose high-value portal actions through an IT-approved API or Playwright Cloud Run MCP server |
| **Interactive MCP Apps** (live Figma, Canva, and Asana canvases inside chat) | **Adaptive experiences (MCP apps)** are on the roadmap | Connect those tools via standard connectors or Custom MCP today and render interactive dashboards or calculators in **Canvas** |
| **Claude Code developer workflows** (`hooks.json`, local terminal, repo refactoring, audit proxies) | Wrong target product for a business web agent | Route software engineering seats to **Gemini CLI or Gemini Code Assist** (which support local filesystems, `hooks.json`, terminal execution, and local MCP), while consolidating knowledge-worker and Cowork seats onto Gemini Enterprise |

### Optional five-minute drill [IT Administrators and Technical Leads]: Unbundle a synthetic Claude Plugin

**Business users:** Skip this technical drill and continue straight to **Step 6: Verify and clean up your workspace**. IT administrators and technical leads can practice separating a bundled Claude Plugin into Gemini components using `starter_pack/migration_samples/claude_plugin_sample.zip` (or the unpacked files inside `starter_pack/migration_samples/claude_plugin_sample/`):

1. Open the four synthetic files: `.claude-plugin/plugin.json`, `skills/q4-escalation-brief/SKILL.md`, `.mcp.json`, and `hooks/hooks.json`.
2. Paste those files into a **New** Gemini task (or attach the bundle if permitted) and send:

```markdown
Unbundle this Claude Plugin (`cymbal-ops-plugin`) for Gemini Enterprise without saving a skill yet:
1. Produce a clean Gemini `SKILL.md` with Claude-only frontmatter (`allowed-tools`, `model`) and `/mnt/skills/` paths removed, keeping the Phase 2 human approval pause intact.
2. Output an "Admin handoff" table splitting the remote HTTPS MCP endpoint (`cymbal-service-desk-remote`) from the local `stdio` server (`local-csv-helper`) and showing where the `PreToolUse` hook moves in Gemini Admin Console.
```

3. Verify Gemini strips `allowed-tools`, `model`, and `/mnt/skills/`, routes `https://mcp.example.com/service-desk/v1` to **Gemini Admin Console > Library > Connectors > + Add MCP Server** (OAuth 2.0 plus PKCE), flags `npx` local `stdio` for built-in replacement or Cloud Run hosting, and maps `PreToolUse` write checks to Admin Console **`Ask`** or **`Block`** policies.

## Step 6: Verify and clean up your workspace (three minutes)

Run these four checks before wrapping up Day 2B:

1. **Memory check:** In a **New** task, ask: `What do you remember about my role, active projects, and report formatting preferences?` Inspect **Customize > Memory > Memory logs** to confirm zero secrets were saved.
2. **Projects and Skills check:** Open your migrated Project and run one test prompt; type `/` in the prompt bar to confirm your migrated Skill appears and runs cleanly.
3. **Optional model comparison (if IT enabled third-party models):** Open the **Auto** selector, run one migrated Skill on **Claude Sonnet 5.5** or **Claude Opus 5.5**, and confirm identical connector access and approval prompts (remembering billing, partner terms, and compliance scope differ from Gemini 4). **Switch the model selector back to `Auto` immediately afterward**—the picker remembers your last model across new tasks, so leaving it on Claude keeps metered third-party billing active.
4. **Clean up synthetic workshop items:** If you practiced with `starter_pack/migration_samples/` on a production corporate account, delete the synthetic `Jordan Taylor` and `Cymbal Retail` lines from **Customize > Memory > Memory logs** (never select **Reset**), delete any test schedule under **Scheduled**, and remove temporary practice Skills via **More options (`...`) > Delete**.

**Note for engineering teams migrating developer repositories:** Map repository-level coding rules cleanly outside the Gemini Enterprise web UI:

* `CLAUDE.md` -> keep concise coding standards (under 200 lines) in version control as `GEMINI.md` or `AGENTS.md` (Gemini Enterprise web UI does not auto-read git files).
* `.claude/skills/` and `.claude/commands/` -> standardize into portable `SKILL.md` bundles following `agentskills.io`.
* `.claude/agents/` and `.claude/settings.json` hooks (`PreToolUse`, `PostToolUse`) -> move to reviewed helper scripts, continuous integration (CI) checks, Admin Console tool policies, or ADK callbacks.
* `.mcp.json` and `claude_desktop_config.json` -> **rotate** (do not merely delete) any secrets previously stored in plaintext, and migrate remote endpoints to OAuth 2.0 plus PKCE.

**Checkpoint:** Your durable Claude preferences appear in **Memory logs**, active Projects hold updated instructions, custom Skills trigger via `/`, Artifacts render cleanly in **Canvas**, duplicate Claude schedules are paused, synthetic training entries are cleaned up, and the model picker is back on **Auto**.
