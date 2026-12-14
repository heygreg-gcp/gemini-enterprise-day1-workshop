# Day 2B: Migrate from Claude to Gemini

**Audience:** Existing Claude users, business power users, and technical leads moving everyday work into Gemini Enterprise  
**Duration:** 30 to 45 minutes (individual quick migration takes 10 to 15 minutes)  
**Prerequisite:** Completed Day 1 sign-in with **Customize > Memory > Control** turned **On** (if you do not have a live Claude account during the workshop, use `starter_pack/migration_samples/claude_exported_memories_sample.md`)

Teams moving from Claude do not have to abandon their tailored instructions, projects, custom skills, or interactive artifacts—and they do not lose access to Claude models. When your administrator enables third-party models in Gemini Admin Console, **Claude Opus 5.5** and **Claude Sonnet 5.5** run on Google Cloud directly inside Gemini's model selector alongside **Gemini 4**, so you keep your preferred model reasoning while gaining live Google Workspace or Microsoft 365 connectors, cloud Scheduled Tasks, and centralized governance.

**Note:** Nothing in Claude is altered during export. Your existing Claude chats, projects, and settings remain intact as a reference until you intentionally pause duplicate schedules.

## Map Claude features to Gemini

Both Claude and Gemini support the open Agent Skills specification (`agentskills.io`) using `SKILL.md` YAML frontmatter and Markdown instructions, which makes moving custom workflows fast and reliable. Use the following table to place each Claude asset in the right Gemini layer rather than dumping everything into Memory:

| What you have in Claude | Where it goes in Gemini | Best-practice migration method |
| :--- | :--- | :--- |
| **Memories and personal preferences** (role, tone, formatting rules) | **Customize > Memory** | Export concise rules into `exported-memories.md`, scrub secrets, and import via prompt |
| **Claude Projects** (standing instructions, files, project decisions) | **Projects** | Export `project-export.md`, create a Gemini Project, attach files, and apply instructions |
| **Custom Skills** (`SKILL.md` bundles created by you or your team) | **Customize > Skills** | Package each custom skill as `<skill-name>.zip` (skip built-in doc skills) and upload via **+ Add skill > Upload** |
| **Claude Artifacts** (interactive dashboards, calculators, diagrams) | **Canvas** live preview or `.html`, `.docx`, `.pptx` files | Export self-contained HTML or source file and prompt Gemini to recreate and wire to live connectors |
| **Scheduled Tasks** (recurring prompts) | **Scheduled** (cloud execution) | Copy prompt and cadence, pause in Claude first, and recreate in Gemini **Scheduled** |
| **Custom Connectors and MCP servers** | Gemini Admin Console **Library > Connectors** | IT admin enables the built-in connector or registers the remote server via **+ Add MCP Server** (OAuth 2.0 plus Proof Key for Code Exchange [PKCE]) |
| **Preferred Claude model reasoning** | Model selector (**Auto** menu) | Switch between **Auto**, **Gemini 4**, and opt-in **Claude Opus 5.5** or **Claude Sonnet 5.5** per task without reconnecting tools |

## Apply four migration best practices before exporting

Apply these practices before copying content out of Claude to keep your Gemini workspace fast, clean, and secure:

1. **Keep Memory lean and separate procedures into Skills:** Keep personal **Memory** short (identity, role, formatting, and standing preferences). Move multi-step workflows and long checklists out of `CLAUDE.md` or Memory into dedicated **Skills**, which load dynamically only when triggered (progressive disclosure).
2. **Skip Claude's built-in document skills:** Do not export Claude's default `docx`, `pptx`, `xlsx`, or `pdf` skills. Gemini generates editable Google Workspace files, Word `.docx`, Excel `.xlsx`, PowerPoint `.pptx`, PDFs, and interactive HTML Canvas dashboards out of the box.
3. **Scrub credentials and stale IDs before importing:** Inspect exported Markdown and `.zip` files before uploading to Gemini. Remove API keys, OAuth tokens, passwords, internal secrets, and hardcoded Claude connector IDs.
4. **Use Account Data Export only for bulk archival recovery:** For active day-to-day items, the copy-paste prompts below take five to 10 minutes and produce clean Markdown. If you have 10 or more archived Claude Projects to audit offline, use Claude **Settings > Privacy > Export Data** to download your `.zip` archive (`projects.json` and `conversations.json`), extract only active rules, and never import raw historical chat transcripts into Gemini Memory.

## Before you begin (two minutes)

Complete these three checks before starting Step 1:

1. Sign in to Claude (web or desktop) and Gemini on web using your company `/cid/` or Workforce Identity Federation (WIF) sign-in link in a clean work browser profile.
2. Send a quick `Hello` in a **New** Gemini task and wait a few seconds for a reply so your personal cloud workspace initializes.
3. Open **Customize > Memory > Control** in Gemini and verify **Memory** is toggled **On**.

## Step 1: Migrate Memories and preferences (five minutes)

Export your standing personal preferences from Claude, review them for accuracy, and load them into Gemini Memory:

1. **Export from Claude:** Open a **New chat** in Claude (outside any Project) and send:

```markdown
Export all of my stored memories, profile preferences, and standing instructions verbatim so I can move them to another AI assistant. Organize into five sections:
1. Instructions (tone, format, "always do" and "never do" rules)
2. Identity (name, location, languages, working hours)
3. Career (role, team, company, core responsibilities)
4. Projects (one concise line per active project with goal, status, and key decisions)
5. Preferences (working style and daily productivity tools)

Output everything in a single Markdown code block (and save as exported-memories.md if file creation is enabled). Confirm if the list is complete.
```

2. **Review and sanitize:** Copy the output (or download `exported-memories.md`) and delete outdated project notes, multi-step procedures that belong in Skills, and any passwords, tokens, or secrets. *(Practicing without Claude? Open `starter_pack/migration_samples/claude_exported_memories_sample.md` instead.)*
3. **Import into Gemini:** Select **New** in Gemini, attach `exported-memories.md` with the **+** button—or paste the text directly into the prompt if corporate browser data loss prevention (DLP) blocks local uploads—and send:

```markdown
Please review the attached or pasted notes exported from my previous AI assistant and save durable role context, formatting rules, and standing preferences to my memory. Skip transient chat trivia, and never store passwords, API keys, or secrets. After saving, list every rule you stored and ask before overwriting any existing memory that conflicts.
```

**Cloud storage tip:** You can also save `exported-memories.md` in Google Drive or OneDrive (when connected) and ask Gemini: `Read exported-memories.md from my Google Drive (or OneDrive) and save my durable role context and formatting preferences to memory.`

## Step 2: Migrate Claude Projects into Gemini Projects (five minutes)

Repeat these steps for each active Claude Project you want to continue in Gemini:

1. **Export from Claude:** Open your Claude Project, start a **New chat** inside that Project, and send:

```markdown
Export this Project so I can recreate it in Gemini. Include:
1. Project name and short description
2. All Project custom instructions verbatim
3. Key decisions, standing constraints, and current status from our recent chats
4. A list of uploaded Project files and what each file is used for

Output everything in a single Markdown code block (and save as project-export.md if file creation is enabled).
```

2. Save `project-export.md` along with the active reference documents, spreadsheets, or PDFs stored in that Claude Project (exclude encrypted files or obsolete drafts).
3. **Recreate in Gemini:** Select **Projects > + New project** in Gemini, enter the matching project name and description, and select **Create**.
4. Inside your new Gemini Project, add `project-export.md` and your reference files using **Add files** (from your computer or Google Drive; if browser DLP blocks local uploads on Microsoft 365, choose **Add text** and paste the key instructions from `project-export.md`), then start a task inside the Project and send:

```markdown
I am migrating this Project from Claude. Read project-export.md and the attached Project reference files, summarize the project goal, standing instructions, and loaded files, and flag any outdated connector names that should map to my connected Google Workspace or Microsoft 365 tools.
```

## Step 3: Migrate Custom Skills (five to 10 minutes)

Custom Skills built for Claude follow the open `SKILL.md` format (YAML frontmatter with lowercase kebab-case `name` up to 64 characters and imperative `description` up to 1,024 characters) and move cleanly into Gemini:

1. **Package custom skills in Claude:** Start a **New chat** in Claude and send:

```markdown
Check my installed skills and list every custom skill created by me or my team (skip built-in document skills such as docx, pptx, xlsx, and pdf).

For each custom skill:
1. Read its SKILL.md instructions and any helper files (scripts, references, or templates).
2. Verify SKILL.md starts with valid YAML frontmatter containing a lowercase kebab-case `name` (matching the folder name) and an imperative `description` stating when to use (and when not to use) the skill.
3. Package each custom skill into a downloadable .zip archive named <skill-name>.zip with SKILL.md at the top level (no nested double folders and no plaintext API keys).
4. List each .zip file created so I can download it.
```

2. Download each `<skill-name>.zip` file without unzipping it.
3. **Upload into Gemini:** Open **Customize > Skills**, select **+ Add skill > Upload**, choose `<skill-name>.zip`, and select **Upload**. Wait roughly 15 seconds for Gemini's automated safety scan to finish.
   * **Corporate DLP fallback:** If browser policy blocks `.zip` uploads, select **+ Add skill > Create manually**, enter the kebab-case **Name**, **Description**, and Markdown **Instructions**, attach any helper script text, and select **Save**.
4. Open the uploaded skill card under **Customize > Skills > Installed** (or **Discover > Created by you**) to verify its **Files** tab, confirm its status shows **Active** (select **Activate** if inactive), and update any Claude-specific connector wording (for example, swapping "Claude Google Drive integration" to your connected Workspace or Microsoft 365 connector).
5. **Share with teammates:** As of December 2026 GA, Skills share user-to-user via **More options (`...`) > Download** and **+ Add skill > Upload** (store approved `.zip` bundles in a shared Drive, SharePoint, or Git catalog). For repeatable numeric or compliance workflows, keep deterministic Python helper scripts inside `scripts/` and test with explicit human approval gates.

## Step 4: Migrate Claude Artifacts (optional, five minutes)

Claude Artifacts (interactive dashboards, calculators, reports, and diagrams) become interactive **Canvas** previews or downloadable `.html`, `.docx`, and `.pptx` files in Gemini:

1. **Export from Claude:** Open the Artifact and select **Download** or **Export**. For interactive React or Mermaid Artifacts, prompt inside that chat:

```markdown
Export this artifact as a single self-contained HTML file with all CSS styles, JavaScript, and inline SVGs bundled so it runs standalone outside Claude.
```

2. **Recreate in Gemini:** Open a **New** task (or your migrated Project), attach the exported file with **+** (or paste the HTML), and send:

```markdown
Recreate this Claude artifact as a self-contained interactive HTML web app (or editable Word .docx, Google Doc, or PowerPoint .pptx) that renders cleanly in Gemini Canvas, preserving all interactive controls and visual clarity. Replace any Claude-specific data bindings with my connected Google Workspace or Microsoft 365 tools if needed.
```

## Step 5: Migrate Scheduled Tasks and Custom MCP servers (optional, five minutes)

Move recurring automations cleanly without double-running notifications:

1. **Pause in Claude first:** Open **Scheduled** in Claude, copy each task's prompt and cadence, and pause or delete the task in Claude so both platforms do not run duplicate jobs.
2. **Recreate in Gemini:** Confirm your time zone under **Settings > Personal > Timezone**, open **New**, and send:

```markdown
Schedule this recurring task to run every [day, time, and city time zone such as America/New_York]:

[Paste your copied task instructions here, noting whether to save outputs in Google Drive or OneDrive and to create unsent drafts only]
```

3. Open **Scheduled** in Gemini to verify the job is **Active**, inspect its **Plan**, and run one immediate preview.
   * **Operational note:** Unattended Scheduled Tasks pause automatically if you do not open an interactive Gemini session for 14 days, and resume automatically the next time you sign in.
4. **Move Custom MCP servers (IT administrator step):** Never paste API keys or `.mcp.json` secrets into user prompts. Hand any custom Claude MCP server URLs to your Gemini Administrator to register centrally under **Gemini Admin Console > Library > Connectors > + Add MCP Server** using OAuth 2.0 with PKCE enabled, HTTP Basic disabled, and least-privilege per-tool policies (`Block` destructive writes, `Ask` on governed writes).

## Step 6: Verify your migrated workspace (three minutes)

Run these three verification checks before closing Claude:

1. **Memory check:** In a **New** Gemini task, ask: `What do you remember about my role, active projects, and report formatting preferences?` Inspect **Customize > Memory > Memory logs** to confirm clean entries with zero secrets.
2. **Skills and Projects check:** Open one migrated Project and ask a test question referencing an attached file; type `/` in the prompt bar to confirm every uploaded custom Skill appears and runs cleanly.
3. **Optional model comparison:** Open the **Auto** model selector in the prompt bar. If your administrator enabled third-party models, run one migrated Skill on **Gemini 4** and once on **Claude Sonnet 5.5** or **Claude Opus 5.5** to confirm identical connector access, Memory recall, and approval controls across models.

**Note for engineering teams migrating developer repositories (`CLAUDE.md`, `.claude/`, `.mcp.json`):** Keep repository-level coding rules under 200 lines in version control, extract reusable procedures into `SKILL.md` bundles following `agentskills.io`, audit `.mcp.json` files to eliminate plaintext secrets in favor of managed OAuth 2.0, and map deterministic CI or repository hooks into reviewed helper scripts or Agent Development Kit (ADK) services.

**Checkpoint:** Your durable Claude Memories appear in **Memory logs**, active Projects hold their files and instructions, custom Skills trigger via `/`, Artifacts render cleanly in **Canvas**, duplicate Claude schedules are paused, and zero plaintext credentials were imported.
