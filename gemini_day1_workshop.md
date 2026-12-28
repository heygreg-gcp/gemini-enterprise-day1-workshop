# Gemini Day 1 value workshop: hands-on lab guide

**Audience:** Business users, analysts, and team leads (zero coding required)
**Time:** 105 minutes of core labs plus a 10-minute break (115 minutes), followed by 25 minutes for Gemini Notebook and cleanup (140 minutes hands-on inside the three-hour workshop)
**Where to work:** Open the exact company Gemini web link shared by your facilitator or IT team (if multiple Google accounts share one browser, use a clean work profile).
**Last updated:** December 28, 2026

> **Four safety rules so you can't break anything today:**
> 1. **Practice addresses are safe:** Put your own email wherever you see `[Your Email]`. Every `@example.com` address in Lab 5 is fake and never delivers.
> 2. **Check approval prompts carefully:** Select **Allow once** (Google Workspace) or **Allow** (Microsoft 365) after reading the details—**never select Always allow**.
> 3. **Protect company data:** Keep internal codenames, client names, and non-public financials out of public Web Search and **Send feedback** screenshots. Share `.zip` Skills via Drive, OneDrive, or SharePoint links—never as email attachments.
> 4. **Keep accounts tidy:** Never select **Reset** on **Memory** (it permanently erases all memories). Switch the model dropdown back to **Auto** if you test Claude.

## Quick start and track picker

Pick the one row below that matches your setup today—follow only your track's prompt in each lab:

| Track | Use this track if | Where your work happens |
| :--- | :--- | :--- |
| **Track A (Google Workspace)** | You use Gmail, Calendar, Drive, Docs, Sheets, Slides, and Chat | Connected Google Workspace apps |
| **Track B (Microsoft 365)** | You use Outlook, Calendar, OneDrive, SharePoint, and Teams | Connected Microsoft 365 apps |
| **Fallback (No connectors yet)** | Connectors aren't active yet, you joined late, or uploads are blocked | Web Search plus uploaded or pasted practice files |

**Required starter files (keep compressed—do not unzip `.zip` files):** `q4_operational_priorities_plan.pdf`, `customer_escalation_sla_policy.pdf`, `sample_rfp_cymbal_retail.pdf`, `variance_sample.xlsx`, plus backup Skills `exec-meeting-prep.zip` and `variance-action-check.zip`.

**No connectors, joined late, or local uploads blocked?** Keep the [Zero-connector paste pack](starter_pack/fallback_paste_pack.md) open in a second tab—it has copy-paste text for every PDF, spreadsheet table, and manual backup Skill (`Create manually`), so you never stall on blocked uploads. Follow the **Fallback** cues in Labs 0, 2, 3, 4, 5, 6, Notebook, and 7.

<details>
<summary>Optional extras (role workbooks, upload tips, and 4-step overview)</summary>

* **Role-specific scenarios:** Swap in Finance, Sales, HR, Legal, or IT Ops workbooks from [Role-based prompt swap pack](starter_pack/role_prompt_pack.md) and `starter_pack/role_workbooks/` in Labs 2, 3, and 5.
* **Printable desk card:** Keep [Gemini attendee quick-reference card](attendee_quick_reference.md) (`starter_pack/attendee_quick_reference.pdf`) open after Day 1.
* **How Gemini works in four steps:** (1) State your finished outcome, (2) Gemini plans and runs steps safely in the cloud without your passwords, (3) steer mid-run or approve sensitive writes, and (4) collect editable docs, sheets, slides, or dashboards.
* **Sensitive files:** Use non-sensitive, unencrypted files during pilots (skip files marked confidential or encrypted by your company's label policies), or use the synthetic `starter_pack/` files.
* **Quick rescues:** Reply in one sentence if Gemini asks a question; select **New** if a task stalls over two minutes.

</details>

---

## Lab 0: Connect your workspace (10 minutes)

**Goal:** Sign in cleanly, connect your tools (or verify Fallback), and run one read-only test.

1. Open your company's exact Gemini web link in a work browser window (use Gemini on web, not the desktop app).
2. **New users only:** Complete the quick welcome screen (**Get started** > role > **Go to Gemini**). *Track B tip: Google Workspace and BigQuery may show under **Connected by default**—that is normal. Select **More apps** to connect **Microsoft 365**.*
3. Open **Customize > Connectors** in the left menu.
4. Set up your track:
   * **Track A (Google Workspace):** Confirm your seven Workspace apps show **Connected**.
   * **Track B (Microsoft 365):** Select **Connect** on **Microsoft 365** and complete Microsoft sign-in. *(New test account hitting `mysite not found`? Open OneDrive once in a new tab for 30 seconds.)*
   * **Fallback:** Start a **New** task, select **+**, and verify **Web Search** works. Try attaching one file with **Upload files**; if your browser blocks uploads, no problem—use [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md).
5. Select **New** and run your track's read-only check:

**Track A:**
```text
Check my Google Calendar for the next five business days and list my three most recently modified Google Drive files. Do not send or modify anything.
```

**Track B:**
```text
Check my Outlook Calendar for the next five business days and list my three most recently modified OneDrive or SharePoint files. Do not send or modify anything.
```

**Fallback:**
```text
Search the web for three major operational priorities in retail operations for 2027 and show them in a short table with source links.
```

**Checkpoint:** Your base apps show **Connected** with real calendar and file results—or, on **Fallback**, Web Search returns a sourced table (and you know whether to use upload or paste mode).

<details>
<summary>Empty test account? Run the optional 3-minute sandbox seeder (Track A and B only)</summary>

Skip this on **Fallback** or if your account already has real emails and files.

1. Open **Customize > Skills > + Add skill > Upload** and select `starter_pack/workshop-seed-data.zip` (do not unzip; wait ~15 seconds for the safety scan). *(Upload blocked? Choose **Create manually**, name it `workshop-seed-data`, and copy the instructions from [starter_pack/workshop-seed-data/SKILL.md](starter_pack/workshop-seed-data/SKILL.md).)*
2. Start a **New** task and run:

   ```text
   Run /workshop-seed-data to populate my Gemini Workshop Sandbox folder.
   ```
3. If permission cards appear, select **Allow once** (Workspace) or **Allow** (Microsoft 365)—never **Always allow**. Wait ~90 seconds for four synthetic files inside **Gemini Workshop Sandbox**.

</details>

<details>
<summary>See Lab 0 reference screenshots</summary>

![Gemini task prompt bar expanded from the plus icon highlighting the Connectors menu item](images/12_ui_toggle_connectors.png)

![Gemini Connectors panel showing seven Google Workspace apps connected: Google Drive, Docs, Sheets, Slides, Gmail, Calendar, and Chat](images/13_ui_workspace_connected.png)

![Gemini Customize Connectors Connected view showing Microsoft 365 verified connected alongside Google Workspace and optional enterprise connectors](images/33_ui_m365_connected.png)

</details>

---

## Lab 1: Teach persistent Memory (10 minutes)

**Goal:** Save personal formatting preferences once and verify a brand-new task remembers them.

1. Open **Customize > Memory**, confirm **Memory** is **On**, and glance at **Memory logs**.
2. Start a **New** task and paste this prompt (put **your own email** in `[Your Email]`):

```text
Hi Gemini. I am [Your Name], [Your Role] on the [Your Team] team. My manager email for practice drafts is [Your Email]. Remember these standing rules for all my reports:
1. Lead with a summary table before any prose.
2. Format USD with commas and cents (for example, $141,000.00).
3. Bold any metric or deadline slipping more than 10%.
4. Keep executive summaries to five bullets or fewer.
```

3. If a Memory preview card appears showing the proposed new line, review it and select **Allow**. *(Note: Memory preview cards approve saving preferences—separate from email or file approval cards.)*
4. Update one rule in plain English:

```text
Change of plan: keep executive summaries to three bullets maximum instead of five.
```

5. Check **Customize > Memory > Memory logs** to verify your updated **three-bullet** rule appears:

![Gemini Customize Memory logs screen showing editable preference entries with standing report formatting, currency formatting, and workflow rules](images/14_ui_memory_logs.png)

6. Start a brand-new **New** task and ask:

```text
What is my maximum bullet count for executive summaries, and how should you format dollar figures?
```

**Checkpoint:** The fresh task recalls **three bullets maximum** and **USD with commas and cents** with zero reminders. **Rule of thumb:** Keep static policies, org charts, and VIP lists in a Drive, SharePoint, or Project file—never in **Memory**, where they can go stale.

---

## Lab 2: Run background executive meeting prep (20 minutes)

**Goal:** Delegate a multi-source briefing, leave mid-run to prove cloud execution, steer live, copy your **Task ID**, and inspect your editable draft.

1. Start a **New** task and run **only your track's prompt** (replace `the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder` with a real non-sensitive meeting if you prefer):

**Track A (Google Workspace):**
```text
Prepare an executive briefing for the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder.
- Check related Gmail, Google Chat, Calendar (use full emails and ignore canceled invites), and Drive files.
- Warn me at the top if any source fails to load instead of skipping it silently.
- Apply my saved Memory rules, surface open risks and decisions needed, save a Google Doc named "Executive Briefing - Draft," and create an unsent Gmail draft to my manager. Do not send the email.
```

**Track B (Microsoft 365):**
```text
Prepare an executive briefing for the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder.
- Check related Outlook mail, Teams messages, Calendar (use full emails and ignore canceled invites), and OneDrive or SharePoint files.
- Warn me at the top if any source fails to load instead of skipping it silently.
- Apply my saved Memory rules, surface open risks and decisions needed, create a Word (.docx) file named "Executive Briefing - Draft," and create an unsent Outlook draft to my manager. Do not send the email.
```

**Fallback (no connectors):** Attach `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf` (or paste Documents 1 and 2 from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md)), then run:
```text
Analyze these two documents plus generic public market context (never search internal codenames, client names, or non-public financials online).
- Separate internal document facts from external web facts, and note any conflicting or missing evidence.
- Apply my saved Memory rules, list three risks and decisions needed, create a Word (.docx) report plus a self-contained HTML summary dashboard, and output a copy-pasteable UNSENT DRAFT email block in chat.
```

2. **Test background execution:** While Gemini works, open **Customize > Connectors** (or **Customize > Memory** on Fallback), wait 10 seconds, then reopen your task from **Tasks** or **Recents**. It keeps running without interruption.
3. **Steer live:** In the same conversation, send:

```text
Add an "Open Questions for Stakeholders" section with three concrete questions tied to the risks you found, and update the draft document.
```

4. **Find your Task ID (for IT support):** Select **More actions (`...`) > Show diagnostic info** and spot the **Copy info** button.
5. **Inspect outputs:** Select **Open** on the generated card to review it in **Canvas**. Confirm any email draft sits unsent in **Drafts** (or as **UNSENT DRAFT** in chat on Fallback). Remember **Safety Rule 2** if a draft permission card appears (**Allow once** / **Allow**, never **Always allow**).

**Checkpoint:** Your brief uses your Memory rules (table first, three-bullet max), survived leaving mid-run, includes **Open Questions**, and left zero sent emails.

<details>
<summary>Details: where files save, optional mobile sync, and IT troubleshooting</summary>

* **Track A:** Gemini creates an `Agents` folder in `My Drive` and saves live editable Google Docs that stay pickable across tasks.
* **Track B:** Canvas previews `.docx` files with inline annotation comments. Session files stay inside a temporary task folder (`/workspace/deliverables/`), so save reusable email-draft attachments to OneDrive or SharePoint first.
* **Fallback:** Download `.docx` or HTML deliverables locally from the task card if you want to keep them.
* **Optional mobile check:** Only if IT deployed the Gemini mobile app via Intune or MDM with SSO, open **Tasks** on your phone mid-run to verify live sync.
* **Multiple Google accounts causing 404?** Use a dedicated work Chrome profile or match the `?authuser=N` slot in your company link.

</details>

---

## Lab 3: Extract, edit, and share a Skill (20 minutes)

**Goal:** Save a repeatable workflow as a **Skill**, add one custom rule, run it with `/`, and export it cleanly.

> **Late or stuck?** Upload `starter_pack/backup_skills/exec-meeting-prep.zip` under **Customize > Skills > + Add skill > Upload** (do not unzip)—or copy it manually via **Create manually** from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md)—and jump straight to **Step 4**.

1. Inside your finished **Lab 2** task, send:

```text
Turn the workflow we just completed into a reusable skill named "exec-meeting-prep".
- Accept an optional meeting name or topic (defaulting to my next priority meeting).
- Gather context from connected tools (or attached/pasted notes and Web Search on Fallback).
- Apply my saved Memory rules, add an Open Questions section, and stage an unsent summary email draft (or UNSENT DRAFT block in chat). Never send automatically.
```

2. Select **Save skill** (or **Create skill**) on the inline card and **wait 25 to 30 seconds** for the safety scan spinner to finish.
3. Open **Customize > Skills** and confirm `exec-meeting-prep` appears under **Installed > Active** (toggle **Active** if needed):

![Gemini Customize Skills catalog showing the Add skill button, Discover and Installed filters, and active reusable user skills](images/15_ui_skills_library.png)

4. Open `exec-meeting-prep` > **More options (`...`) > Edit manually**. Under output formatting, add:
   `Always include a "Pre-Read Links" table at the bottom listing every source referenced.`
   Select **Save** and wait ~10 seconds for `Skill saved.` *(Already included if you pasted from `fallback_paste_pack.md`—skip to Step 5.)*
5. Start a **New** task, type `/` in the prompt box, pick **`exec-meeting-prep`**, and add only the short ending below *(alternative: open the Skill and select **Use now**)*:
   * **Track A or B:** `for the Q4 Operational Priorities review.`
   * **Fallback:** *(Attach or paste Documents 1 and 2 from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md).)* `for the Q4 Operational Priorities review using these documents.`
6. **Export to share:** Open `exec-meeting-prep` > **More options (`...`) > Download** to save a `.zip`. Share via **Drive, OneDrive, or SharePoint link** (never email `.zip` attachments—security filters may quarantine them). Teammates import via **+ Add skill > Upload** (or update via **Replace skill**); admins govern active skills under **Gemini Admin Console > Library > Skills**. *(Upload-blocked teammates can share the plain-text instructions via **Create manually**.)*

![Gemini Skill detail modal with the More options menu open highlighting Use now, Edit with Gemini, Edit manually, Download, Replace skill, Deactivate, and Delete](images/32_ui_skill_download_share.png)

**Checkpoint:** Running `/exec-meeting-prep` produces your full brief including the new **Pre-Read Links** table and exports cleanly as a `.zip`.

<details>
<summary>Optional: tour curated Skills and Plugins (1 minute)</summary>

Open **Customize > Skills** and **Customize > Plugins** to browse pre-built bundles. New or restricted tenants often show `No plugins are available` until IT turns them on in Gemini Admin Console.

</details>

---

## Break and catch-up buffer (10 minutes)

Stretch and grab water. **Behind on Lab 3?** Upload `starter_pack/backup_skills/exec-meeting-prep.zip` (do not unzip)—or paste it via **Create manually** from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md)—so everyone starts Lab 4 together.

---

## Lab 4: Automate Scheduled Tasks (10 minutes)

**Goal:** Set your time zone once, schedule a recurring morning brief, tweak its **Plan**, and run an instant preview.

Scheduling heavy morning briefs ahead of work hours (for example, 6:30 AM) lets them open in seconds instead of waiting 45 to 60 seconds for live checks; follow up at 9 AM with a quick `"Check for anything urgent since 6:30 AM."`

1. Open **Settings > Personal > Timezone** and pick your local time zone.
2. Start a **New** task and paste **only your track's prompt** (no brackets needed on Track A or B):

**Track A (Google Workspace):**
```text
Every Monday at 8 AM in my saved time zone, scan my Google Calendar for the week ahead and unread Gmail from the past three days, then build a prioritized Weekly Kickoff Brief with top three actions.
```

**Track B (Microsoft 365):**
```text
Every Monday at 8 AM in my saved time zone, scan my Outlook Calendar for the week ahead and unread Outlook mail from the past three days, then build a prioritized Weekly Kickoff Brief with top three actions.
```

**Fallback (no connectors):**
```text
Every Monday at 8 AM in my saved time zone, search the web for major news and regulatory updates in [your industry, such as retail] from the past seven days, and build a three-bullet Weekly Market Brief with source links.
```

3. Open **Scheduled** in the left menu and confirm your new job appears there. *(Typing a time in normal chat does not register a schedule unless it shows here. **+ New scheduled task** opens guided chat; **Fallback** users testing starter templates should pick **Research digest**, while **Track B** users should verify Outlook and Teams are named in the Plan.)*
4. Open the row's **`...`** menu (**Edit with Gemini**, **Pause**, or **Delete**). Add one line to its **Plan**:
   * **Track A or B:** `Also flag any back-to-back meetings exceeding three hours.`
   * **Fallback:** `Also highlight one competitor announcement.`
5. **Preview immediately:** Open your schedule's bottom chat box and send:

```text
Run a one-time test execution of this scheduled brief right now so I can preview the output.
```

**Note:** Active schedules pause automatically after 14 days without an interactive Gemini sign-in and resume on your next visit.

**Checkpoint:** Your updated schedule appears under **Scheduled** and returns a grounded preview right away.

---

## Lab 5: Verify exact math and approval gates (20 minutes)

**Goal:** Prove Gemini runs exact spreadsheet calculations (no guessing) and pauses for review before creating any email draft.

Gemini handles Finance quotas, Sales attainment, HR headcount, or Ops SLAs the exact same way: **verify exact numbers first, approve outreach second.**

> **Recommended fast path (or upload blocked):** Upload `starter_pack/backup_skills/variance-action-check.zip` (do not unzip)—or paste it via **Create manually** from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md)—and skip directly to **Step 3** to stay inside the 20-minute slot.

1. **Sample data (`starter_pack/variance_sample.xlsx`):** Fake regional sales rows using non-delivering `@example.com` emails:

| Region | Category | Target revenue (USD) | Actual revenue (USD) | Owner email |
| :--- | :--- | :--- | :--- | :--- |
| North | Enterprise | \$420,000 | \$465,000 | `north-lead@example.com` |
| Central | Enterprise | \$380,000 | \$312,000 | `central-lead@example.com` |
| West | MidMarket | \$290,000 | \$248,000 | `west-lead@example.com` |
| North | MidMarket | \$210,000 | \$224,500 | `north-lead@example.com` |
| Central | MidMarket | \$195,000 | \$164,000 | `central-lead@example.com` |

2. Start a **New** task to create your two-phase Skill (wait 25 to 30 seconds after selecting **Save skill**):

```text
Create a reusable skill named "variance-action-check".
Phase 1: Read the attached .xlsx/.csv file (or pasted table). Use exact decimal calculations—never estimate in prose—to compute dollar and % differences per row, flag rows more than 10% below target, build a formatted spreadsheet report, and build a self-contained single-page HTML dashboard named "variance_kpi_dashboard.html".
Phase 2: Stop and ask my approval showing the exact flagged total and recipient emails before drafting outreach. After approval, create an unsent Gmail or Outlook draft (or a downloadable .eml file plus UNSENT DRAFT block in chat if no email connector is enabled). Never send automatically.
```

3. Start a **New** task, attach `variance_sample.xlsx` via **+ > Upload files** *(**Fallback / upload blocked:** paste the Step 1 table right below the prompt instead)*, and run:

```text
Run /variance-action-check on this quarterly regional sales revenue data.
```

4. **Check Phase 1 numbers and dashboard:** Confirm Gemini reports **`-$141,000.00`** total flagged shortfall (three rows), stops cleanly with **zero drafts created**, and select **Open** on `variance_kpi_dashboard.html` in **Canvas**:

![Gemini Canvas displaying the generated Quarterly Variance KPI Dashboard alongside the Phase 2 human approval pause showing exact $141,000.00 shortfall and zero drafts created](images/31_ui_variance_kpi_dashboard.png)

5. **Reject, filter, and approve:** Use the row matching what appears on your screen:

| What appears on screen | Step 5a: Reject and refine | Step 5b: Approve after filtering |
| :--- | :--- | :--- |
| **Chat-only Phase 2 pause** *(Fallback or default Allow policy)* | Reply with the filter prompt below | Reply `Approved—create the draft` (Fallback gets `.eml` + `UNSENT DRAFT`) |
| **Permission card — Microsoft 365** *(IT set draft = `Ask`)* | Select **Not now**, then reply below | Select **Allow** (never **Always allow**) |
| **Permission card — Google Workspace** *(IT set draft = `Ask`)* | Select **Deny**, then reply below | Select **Allow once** (never **Always allow**) |

Filter prompt for **Step 5a**:
```text
Do not create the draft yet. Exclude the MidMarket category and re-run Phase 1 and Phase 2.
```

6. Verify the updated result shows **only Central Enterprise at `-$68,000.00` (`-17.89%`)** with `west-lead@example.com` removed. Complete **Step 5b** and confirm one single unsent draft sits in **Drafts** (or as `.eml` + `UNSENT DRAFT` on Fallback) addressed only to `central-lead@example.com`.

**Checkpoint:** Exact `-$141,000.00` → reject/filter → exact `-$68,000.00` (`-17.89%`) → one unsent draft to `central-lead@example.com` *(or `.eml` + `UNSENT DRAFT` on Fallback)* with zero sent emails.

<details>
<summary>Optional: department role swap (Finance example) and technical details</summary>

* **Role swaps:** Upload a department workbook from `starter_pack/role_workbooks/` (or paste its table from `starter_pack/role_prompt_pack.md`). Finance example below flags `+$95,400.00` (`+$66,150.00` excluding `CC-522`):

![Gemini Finance role swap output showing exact $95,400.00 combined overrun across CC-104, CC-211, and CC-522 with Phase 2 approval stop and zero email drafts created](images/40_ui_finance_role_swap.png)

* **Example M365 permission card** *(appears only when IT sets Outlook draft creation to `Ask`)*:

![Gemini Agent needs your permission approval card for a Microsoft 365 Outlook draft showing subject Action Required Q4 Variance Mitigation Plan Central Enterprise and Not now and Allow buttons](images/16_ui_hitl_approval_card.png)

* **For analysts, developers, and security teams:** Canvas HTML must be self-contained (external font and chart CDNs are blocked); branded slide Skills should reuse `.pptx` templates, never `.potx`. Inspect `scripts/compute_variance.py` and zero-trust isolation in the **Technical addendum** of [Day 2A: Enterprise connectors](day2_enterprise_connectors.md).

</details>

---

## Lab 6: Organize files in a Project and run parallel work (15 minutes)

**Goal:** Group shared reference files inside a **Project** and run three departmental briefs at the same time.

1. Beside **Projects**, select **+ New project**, name it `2027 Strategic Planning` *(Projects are renamed rather than deleted in the web app)*, and select **Create project**.
2. Open the **Files** tab > **Add files** and add two reference docs:
   * **Track A / B:** Select **Google Drive**, **Microsoft 365**, or **Upload files** for `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf`.
   * **Fallback (or upload blocked):** Select **Add text** and paste **Document 1** and **Document 2** as two separate entries from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md).

![Gemini Project Files tab with the Add files menu expanded showing Upload files, Google Drive, Microsoft 365, and Add text options](images/35_ui_project_add_files.png)

3. Return to **Tasks** and run:

```text
Using our Project files and generic public web context (never search internal codenames, client names, or non-public financials online), work in parallel to create three one-page briefs—Operations, Finance, and Customer Success—each with:
1. Top three impacts from our plan
2. Biggest execution risk
3. One concrete Day 30 milestone
Separate internal facts from web sources, include a "Conflicting or Missing Evidence" section, and end with one master comparison table.
```

4. Select **Show summary** and expand **Subagents** to see all three parallel helper tasks alongside **Context** and **Output** *(tip: keep parallel runs to three to five inside the 10-active-task limit)*.

![Gemini Task details summary panel showing parallel subtask execution checklist and Subagents counter alongside live generated briefs](images/17_ui_parallel_subagents.png)

**Checkpoint:** Your Project holds both reference files, **Show summary > Subagents** shows three parallel runs, and Gemini returns one master comparison table.

---

## Closeout sprint: cited synthesis in Gemini Notebook (15 minutes)

> **Availability note:** If **Gemini Notebook** is missing from your sidebar and **Customize navigation**, skip straight to **Lab 7**.

1. Select **Gemini Notebook** (check **1 more** if collapsed) > **+ New notebook**.
2. Add `sample_rfp_cymbal_retail.pdf` and `customer_escalation_sla_policy.pdf` using **Upload files** or **Drive** *(Microsoft 365: **Upload files** or **Copied text**)*. *(**Fallback / upload blocked:** choose **Copied text** and add Documents 2 and 3 from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md) as **two separate** named sources so citations stay clean.)*
3. Ask:

```text
Summarize the mandatory evaluation criteria, key deadlines, and any Q1 2027 compliance or roadmap gaps across these sources.
```

4. Select any inline citation number to verify the exact source passage.
5. In **Studio**, create **one** synthesis output (such as a **Mind Map**; optionally start an **Audio Overview** in the background while wrapping up):

![Gemini Notebook for business Studio panel displaying Audio Overview, Slide Deck, Video Overview, Mind Map, Reports, Flashcards, Quiz, and Infographic options](images/19_ui_notebook_studio.png)

**Checkpoint:** Clickable inline citations open the exact passage, one **Studio** deliverable renders, and Q1 2027 compliance items are flagged as future roadmap targets (not December GA).

---

## Lab 7: Clean up and bookmark support (10 minutes)

1. **Delete practice schedule:** **Scheduled** > **`...` > Delete**.
2. **Tidy Skills:** **Customize > Skills > Installed** > **Deactivate** or **Delete** any practice Skill you don't want to keep.
3. **Remove synthetic Memory lines:** **Customize > Memory > Memory logs** > **Edit this memory** > delete only synthetic workshop lines > **Save**.

> **Warning:** Never select **Reset** on the **Control** tab in a real work account—it permanently erases all saved personal memories.

4. **Remove drafts and temp files:** Move **Gemini Workshop Sandbox** to Trash/Recycle bin (**Fallback:** delete downloaded `.docx`, `.eml`, or `.html` files). Discard test drafts directly in **Gmail > Drafts** or **Outlook > Drafts**. Remove practice files from your Lab 6 Project (or rename it for real work).
5. **Bookmark help and next steps:**
   * **Product ideas only:** In-app **Send feedback** (one-way, no ticket or response SLA; never attach confidential screenshots).
   * **Bugs, broken connectors, or errors:** Send your **Task ID** (**`...` > Show diagnostic info > Copy info**) to your **Gemini Administrator** to open a Support Case in [Gemini Admin Console](https://gemini.admin.google.com).
   * **Docs and Day 2:** [Gemini user guide](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user) · [Release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) · [Example use cases](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/use-cases/example-use-cases) · [Day 2: Scale and migrate](day2_overview.md) (connect business apps or migrate from Claude, Glean, ChatGPT Enterprise, or Copilot).

---

## Bonus self-paced sprint: model choice and visuals (10 minutes)

* **Compare models (only if enabled by your admin):** Open the **Auto** selector to test another model on your Lab 2 brief or `sample_rfp_cymbal_retail.pdf` (paste Document 3 from [fallback_paste_pack.md](starter_pack/fallback_paste_pack.md) if uploads are blocked):
  * **Auto:** Best everyday default (smart routing across Google models).
  * **Gemini Neon / Hydrogen / Carbon / Helium:** Faster versus deeper Google models included in your plan (labels may still show a `Gemini 4` prefix).
  * **Claude Opus 5.5 / Sonnet 5.5:** Optional extra-cost partner models—**switch the dropdown back to `Auto` right after**, because the selector remembers your last model.

![Gemini task prompt bar with the Auto model selector dropdown open showing Auto, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini 4 Carbon, Claude Opus 5.5, and Claude Sonnet 5.5](images/18_ui_model_selector.png)

* **Create visual assets:** Turn your Lab 5 HTML dashboard into an ROI calculator, generate a one-page infographic summary, or draft an eight-second **Veo** video concept.
