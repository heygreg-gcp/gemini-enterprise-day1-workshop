# Day 1: Track A (Google Workspace)

**Audience:** Business users, analysts, and team leads using Gmail, Calendar, Drive, Docs, Sheets, Slides, and Chat (zero coding required)
**Time:** 105 minutes of core labs plus a 10-minute break (115 minutes), followed by 25 minutes for Gemini Notebook and cleanup
**Where to work:** Open your company's exact Gemini web link. If you encounter unexpected sign-in or permissions issues, open an Incognito window or a separate work browser profile.
**Product documentation:** See the [User guide overview](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user).
**Last updated:** December 29, 2026

> **Three safety rules so you can't break anything today:**
> 1. **Practice addresses are safe:** Put your own email wherever you see `[Your Email]`. Every `@example.com` address in Lab 5 is fake and never delivers.
> 2. **Check approval prompts carefully:** Select **Allow once** after reading the details—**never select Always allow**.
> 3. **Protect company data and keep accounts tidy:** Keep internal codenames, client names, and non-public financials out of public Web Search and **Send feedback** screenshots. Share `.zip` Skills via Drive links—never as email attachments. Never select **Reset** on **Memory** (it permanently erases all memories).

<details>
<summary>Optional extras (role workbooks and quick rescues)</summary>

* **Role-specific scenarios:** Swap in Finance, Sales, HR, Legal, or IT Ops workbooks from [Role-based prompt swap pack](starter_pack/role_prompt_pack.md) and `starter_pack/role_workbooks/` in Labs 2, 3, and 5.
* **Synthetic practice data:** Use non-sensitive, unencrypted files or the synthetic `starter_pack/` files during the workshop.
* **Quick rescues:** Reply in one sentence if Gemini asks a question; select **New** if a task stalls over two minutes.

</details>

---

## Lab 0: Connect Google Workspace (10 minutes)

**Goal:** Sign in cleanly, confirm your seven Google Workspace apps show **Connected**, and run one read-only check. **Documentation:** See [Connect and manage connectors](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/customize-connectors) and [Connectors in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/connectors).

1. Open your company's exact Gemini web link in a browser window (use Gemini on web).
2. **New users only:** Complete the quick welcome screen (**Get started** > role > **Go to Gemini**).
3. Open **Customize > Connectors** in the left menu and confirm **Google Drive**, **Google Docs**, **Google Sheets**, **Google Slides**, **Gmail**, **Google Calendar**, and **Google Chat** show **Connected**.
4. Select **New** and run this read-only check:

```text
Check my Google Calendar for the next five business days and list my three most recently modified Google Drive files. Do not send or modify anything.
```

**Note:** Track A read-only runs may auto-create two empty folders in Drive (`Google Calendar and Google Drive files summary` and `deliverables`) at task start—that is normal and does not modify your existing files.

**Checkpoint:** All seven Workspace apps show **Connected**, and Gemini returns real calendar and Drive results with zero sends or edits.

<details>
<summary>Empty test account? Run the optional 3-minute sandbox seeder</summary>

Skip this if your account already has real emails and files.

1. Open **Customize > Skills > + Add skill > Upload** and select `starter_pack/workshop-seed-data.zip` (do not unzip; wait about 15 seconds for the safety scan). **Upload blocked?** Select **Create manually**, name it `workshop-seed-data`, and copy the instructions from [starter_pack/workshop-seed-data/SKILL.md](starter_pack/workshop-seed-data/SKILL.md).
2. Start a **New** task and run:

   ```text
   Run /workshop-seed-data to populate my Gemini Workshop Sandbox folder.
   ```
3. If permission cards appear, select **Allow once**—never **Always allow**. Wait ~90 seconds for four synthetic files inside **Gemini Workshop Sandbox**.

</details>

<details>
<summary>See Lab 0 reference screenshots</summary>

![Gemini task prompt bar expanded from the plus icon highlighting the Connectors menu item](images/12_ui_toggle_connectors.png)

![Gemini Connectors panel showing seven Google Workspace apps connected: Google Drive, Docs, Sheets, Slides, Gmail, Calendar, and Chat](images/13_ui_workspace_connected.png)

</details>

---

## Lab 1: Teach persistent Memory (10 minutes)

**Goal:** Save personal formatting preferences once and verify a brand-new task remembers them. **Documentation:** See [Personalize Gemini with memory](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/personalize-memory).

1. Open **Customize > Memory**, confirm **Memory** is **On**, and glance at **Memory logs**.
2. Start a **New** task and paste this prompt (put **your own email** in `[Your Email]`):

```text
Hi Gemini. I am [Your Name], [Your Role] on the [Your Team] team. My manager email for practice drafts is [Your Email]. Remember these standing rules for all my reports:
1. Lead with a summary table before any prose.
2. Format USD with commas and cents (for example, $141,000.00).
3. Bold any metric or deadline slipping more than 10%.
4. Keep executive summaries to five bullets or fewer.
```

3. If a Memory preview card appears showing the proposed new line, review it and select **Allow**. **Note:** Memory preview cards approve saving preferences; they are separate from email or file approval cards.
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

**Checkpoint:** The fresh task recalls **three bullets maximum** and **USD with commas and cents** with zero reminders. **Rule of thumb:** Keep static policies, org charts, and VIP lists in a Drive or Project file—never in **Memory**, where they can go stale.

---

## Lab 2: Run background executive meeting prep (20 minutes)

**Goal:** Delegate a multi-source briefing, leave mid-run to prove cloud execution, steer live, copy your **Task ID**, and inspect your editable Google Doc draft. **Documentation:** See [Start and run tasks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/run-tasks), [Manage tasks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/manage-tasks), and [Preview and download task outputs](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/work-with-outputs).

1. Start a **New** task and run this prompt (replace `the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder` with a real non-sensitive meeting if you prefer):

```text
Prepare an executive briefing for the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder.
- Check related Gmail, Google Chat, Calendar (use full emails and ignore canceled invites), and Drive files.
- Warn me at the top if any source fails to load instead of skipping it silently.
- Apply my saved Memory rules, surface open risks and decisions needed, save a Google Doc named "Executive Briefing - Draft," and create an unsent Gmail draft to my manager. Do not send the email.
```

2. **Test background execution:** While Gemini works, open **Customize > Connectors**, wait 10 seconds, then reopen your task from **Tasks** or **Recents**. It keeps running without interruption.
3. **Steer live:** In the same conversation, send:

```text
Add an "Open Questions for Stakeholders" section with three concrete questions tied to the risks you found, and update the draft document.
```

4. **Find your Task ID (for IT support):** Select **More actions (`...`) > Show diagnostic info** and spot the **Copy info** button.
5. **Inspect outputs:** Select **Open** on the generated card to review the Google Doc in **Canvas**. Confirm the email draft sits unsent in **Gmail > Drafts**. If a draft permission card appears, select **Allow once**—never **Always allow**.

**Checkpoint:** Your brief uses your Memory rules (table first, three-bullet max), survived leaving mid-run, includes **Open Questions**, and left zero sent emails.

<details>
<summary>Details: where Google Docs save and sign-in troubleshooting</summary>

* **Where files save:** Gemini creates an `Agents` folder in `My Drive` and saves live editable Google Docs that stay pickable across tasks.
* **Unexpected sign-in or permissions errors?** Open an Incognito window (or a separate work browser profile) signed in only to your work account.

</details>

---

## Lab 3: Extract, edit, and share a Skill (20 minutes)

**Goal:** Save a repeatable workflow as a **Skill**, add one custom rule, run it with `/`, and export it cleanly. **Documentation:** See [Create skills](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/create-skills), [Automate tasks with skills](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/use-skills), and [Manage skills](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/manage-skills).

> **Late or stuck?** Upload `starter_pack/backup_skills/exec-meeting-prep.zip` under **Customize > Skills > + Add skill > Upload** (do not unzip) and jump straight to **Step 4**.

1. Inside your finished **Lab 2** task, send:

```text
Turn the workflow we just completed into a reusable skill named "exec-meeting-prep".
- Accept an optional meeting name or topic (defaulting to my next priority meeting).
- Gather context from connected Gmail, Google Chat, Calendar, and Drive files.
- Apply my saved Memory rules, add an Open Questions section, and stage an unsent Gmail draft. Never send automatically.
```

2. Select **Save skill** (or **Create skill**) on the inline card and **wait 25 to 30 seconds** for the safety scan spinner to finish.
3. Open **Customize > Skills** and confirm `exec-meeting-prep` appears under **Installed > Active** (toggle **Active** if needed):

![Gemini Customize Skills catalog showing the Add skill button, Discover and Installed filters, and active reusable user skills](images/15_ui_skills_library.png)

4. Open `exec-meeting-prep` > **More options (`...`) > Edit manually**. Under output formatting, add:
   `Always include a "Pre-Read Links" table at the bottom listing every source referenced.`
   Select **Save** and wait ~10 seconds for `Skill saved.`
5. Start a **New** task, type `/` in the prompt box, pick **`exec-meeting-prep`**, and add:
   `for the Q4 Operational Priorities review.`
   **Alternative:** Open the Skill and select **Use now**.
6. **Export to share:** Open `exec-meeting-prep` > **More options (`...`) > Download** to save a `.zip`. Share via a **Google Drive link** (never email `.zip` attachments—security filters may quarantine them). Teammates import via **+ Add skill > Upload** (or update via **Replace skill**); admins govern active skills under **Gemini Admin Console > Library > Skills**.

![Gemini Skill detail modal with the More options menu open highlighting Use now, Edit with Gemini, Edit manually, Download, Replace skill, Deactivate, and Delete](images/32_ui_skill_download_share.png)

**Checkpoint:** Running `/exec-meeting-prep` produces your full brief including the new **Pre-Read Links** table and exports cleanly as a `.zip`.

---

## Break and catch-up buffer (10 minutes)

Stretch and grab water. **Behind on Lab 3?** Upload `starter_pack/backup_skills/exec-meeting-prep.zip` (do not unzip) so everyone starts Lab 4 together.

---

## Lab 4: Automate Scheduled Tasks (10 minutes)

**Goal:** Set your time zone once, schedule a recurring morning brief, tweak its **Plan**, and run an instant preview. **Documentation:** See [Configure settings](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/settings) and [Automate recurring work with scheduled tasks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/scheduled-tasks).

Scheduling heavy morning briefs ahead of work hours (for example, 6:30 AM) lets them open in seconds instead of waiting 45 to 60 seconds for live checks; follow up at 9 AM with a quick `"Check for anything urgent since 6:30 AM."`

1. Open **Settings > Personal > Timezone** and pick your local time zone.
2. Start a **New** task and paste:

```text
Every Monday at 8 AM in my saved time zone, scan my Google Calendar for the week ahead and unread Gmail from the past three days, then build a prioritized Weekly Kickoff Brief with top three actions.
```

3. Open **Scheduled** in the left menu and confirm your new job appears there. Typing a time in normal chat does not register a schedule unless it appears on this page. Select **+ New scheduled task** to open guided chat.
4. Open the row's **`...`** menu (**Edit with Gemini**, **Pause**, or **Delete**). Add one line to its **Plan**:
   `Also flag any back-to-back meetings exceeding three hours.`
5. **Preview immediately:** Open your schedule's bottom chat box and send:

```text
Run a one-time test execution of this scheduled brief right now so I can preview the output.
```

**Note:** Active schedules pause automatically after 14 days without an interactive Gemini sign-in and resume on your next visit.

**Checkpoint:** Your updated schedule appears under **Scheduled** and returns a grounded preview right away.

---

## Lab 5: Verify exact math and approval gates (20 minutes)

**Goal:** Prove Gemini runs exact spreadsheet calculations (no guessing) and pauses for review before creating any Gmail draft. **Documentation:** See [Preview and download task outputs](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/work-with-outputs).

Gemini handles Finance quotas, Sales attainment, HR headcount, or Operations service level agreements (SLAs) the same way: **verify exact numbers first, approve outreach second.**

> **Recommended fast path:** Upload `starter_pack/backup_skills/variance-action-check.zip` (do not unzip) and skip directly to **Step 3** to stay inside the 20-minute slot.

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
Phase 1: Read the attached .xlsx/.csv file. Use exact decimal calculations—never estimate in prose—to compute dollar and % differences per row, flag rows more than 10% below target, build a formatted Google Sheet report, and build a self-contained single-page HTML dashboard named "variance_kpi_dashboard.html".
Phase 2: Stop and ask my approval showing the exact flagged total and recipient emails before drafting outreach. After approval, create an unsent Gmail draft. Never send automatically.
```

3. Start a **New** task, attach `variance_sample.xlsx` via **+ > Attach file**, and run:

```text
Run /variance-action-check on this quarterly regional sales revenue data.
```

4. **Check Phase 1 numbers and dashboard:** Confirm Gemini reports **`-$141,000.00`** total flagged shortfall (three rows), stops cleanly with **zero drafts created**, and select **Open** on `variance_kpi_dashboard.html` in **Canvas**:

![Gemini Canvas displaying the generated Quarterly Variance KPI Dashboard alongside the Phase 2 human approval pause showing exact $141,000.00 shortfall and zero drafts created](images/31_ui_variance_kpi_dashboard.png)

*Note: This reference screenshot shows an equivalent Microsoft 365 and Excel run; on Track A, Gemini produces a Google Sheet report and an unsent Gmail draft.*

5. **Reject, filter, and approve:** Use the row matching what appears on your screen:

| What appears on screen | Step 5a: Reject and refine | Step 5b: Approve after filtering |
| :--- | :--- | :--- |
| **Chat-only Phase 2 pause** *(default Allow policy)* | Reply with the filter prompt below | Reply `Approved—create the draft` |
| **Gmail permission card** *(IT set draft = `Ask`)* | Select **Deny**, then reply below | Select **Allow once** (never **Always allow**) |

Filter prompt for **Step 5a**:
```text
Do not create the draft yet. Exclude the MidMarket category and re-run Phase 1 and Phase 2.
```

6. Verify the updated result shows **only Central Enterprise at `-$68,000.00` (`-17.89%`)** with `west-lead@example.com` removed. Complete **Step 5b** and confirm one single unsent draft sits in **Gmail > Drafts** addressed only to `central-lead@example.com`.

**Checkpoint:** Exact `-$141,000.00` → reject and filter → exact `-$68,000.00` (`-17.89%`) → one unsent draft to `central-lead@example.com` with zero sent emails.

<details>
<summary>Optional: department role swap (Finance example)</summary>

* **Role swaps:** Upload a department workbook from `starter_pack/role_workbooks/` (or paste its table from `starter_pack/role_prompt_pack.md`). Finance example below flags `+$95,400.00` (`+$66,150.00` excluding `CC-522`):

![Gemini Finance role swap output showing exact $95,400.00 combined overrun across CC-104, CC-211, and CC-522 with Phase 2 approval stop and zero email drafts created](images/40_ui_finance_role_swap.png)

</details>

---

## Lab 6: Organize files in a Project and run parallel work (15 minutes)

**Goal:** Group shared reference files in a **Project** and run three departmental briefs at the same time. **Documentation:** See [Create and manage projects](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/create-projects), [Add files to a project](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/project-files), and [Work on tasks in a project](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/project-tasks).

1. Beside **Projects**, select **+ New project**, name it `2027 Strategic Planning` (Projects are renamed rather than deleted in the web app), and select **Create project**.
2. Open the **Files** tab > **Add files** and choose **Google Drive** or **Upload files** for `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf`.

![Gemini Project Files tab with the Add files menu expanded showing Upload files, Google Drive, Microsoft 365, and Add text options](images/35_ui_project_add_files.png)

3. Return to **Tasks** and run:

```text
Using our Project files and generic public web context (never search internal codenames, client names, or non-public financials online), work in parallel to create three one-page briefs—Operations, Finance, and Customer Success—each with:
1. Top three impacts from our plan
2. Biggest execution risk
3. One concrete Day 30 milestone
Separate internal facts from web sources, include a "Conflicting or Missing Evidence" section, and end with one master comparison table.
```

4. Select **Show summary** and expand **Subagents** to see all three parallel helper tasks alongside **Context** and **Output**. **Tip:** Keep parallel runs to three to five inside the 10-active-task limit.

![Gemini Task details summary panel showing parallel subtask execution checklist and Subagents counter alongside live generated briefs](images/17_ui_parallel_subagents.png)

**Checkpoint:** Your Project holds both reference files, **Show summary > Subagents** shows three parallel runs, and Gemini returns one master comparison table.

---

## Closeout sprint: cited synthesis in Gemini Notebook (15 minutes)

**Documentation:** See [Gemini Notebook for business](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/notebook) and [Create notebooks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/notebook/create-notebooks).

> **Availability note:** If **Gemini Notebook** is missing from your sidebar and **Customize navigation**, skip straight to **Lab 7**.

1. Select **Gemini Notebook** (check **1 more** if collapsed) > **+ New notebook**.
2. Add `sample_rfp_cymbal_retail.pdf` and `customer_escalation_sla_policy.pdf` using **Upload files** or **Google Drive**.
3. Ask:

```text
Summarize the mandatory evaluation criteria, key deadlines, and any compliance or roadmap gaps across these sources.
```

4. Select any inline citation number to verify the exact source passage.
5. In **Studio**, create **one** synthesis output (such as a **Mind Map**; optionally start an **Audio Overview** in the background while wrapping up):

![Gemini Notebook for business Studio panel displaying Audio Overview, Slide Deck, Video Overview, Mind Map, Reports, Flashcards, Quiz, and Infographic options](images/19_ui_notebook_studio.png)

**Checkpoint:** Clickable inline citations open the exact passage, one **Studio** deliverable renders, and roadmap compliance items are flagged as future targets (not general availability).

---

## Lab 7: Clean up and bookmark support (10 minutes)

1. **Delete practice schedule:** **Scheduled** > **`...` > Delete**.
2. **Tidy Skills:** **Customize > Skills > Installed** > **Deactivate** or **Delete** any practice Skill you don't want to keep.
3. **Remove synthetic Memory lines:** **Customize > Memory > Memory logs** > **Edit this memory** > delete only synthetic workshop lines > **Save**.

> **Warning:** Never select **Reset** on the **Control** tab in a real work account—it permanently erases all saved personal memories.

4. **Remove drafts and temp files:** Move **Gemini Workshop Sandbox** in Drive to Trash. Discard test drafts directly in **Gmail > Drafts**. Remove practice files from your Lab 6 Project (or rename it for real work).
5. **Bookmark help and next steps:**
   * **Optional desk card (post-workshop takeaway):** Download [attendee_quick_reference.pdf](starter_pack/attendee_quick_reference.pdf) ([Markdown](attendee_quick_reference.md)).
   * **Product ideas only:** In-app **Send feedback** (one-way, no ticket or response SLA; never attach confidential screenshots). See [Report an issue or share feedback](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/feedback).
   * **Bugs, broken connectors, or errors:** Send your **Task ID** (**`...` > Show diagnostic info > Copy info**) to your **Gemini Administrator** to open a Support Case in [Gemini Admin Console](https://gemini.admin.google.com).
   * **Documentation and Day 2:** [User guide overview](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user) · [Enterprise, Enterprise Plus, and Pay-as-you-go plans release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) · [Gemini use cases](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/use-cases/example-use-cases) · [Day 2: Scale and migrate](day2_overview.md).
