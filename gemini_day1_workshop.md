# Gemini Day 1 value workshop: hands-on lab guide

**Audience:** Business users, knowledge workers, analysts, and team leads (zero coding required)
**Duration:** 105 minutes guided core labs (Labs 0 to 3, a 10-minute break, then Labs 4 to 6), plus 25 minutes for Gemini Notebook (15 minutes) and Lab 7 cleanup plus ongoing support (10 minutes)
**Where to work:** Gemini on web (use the exact company sign-in link shared by your IT team or posted in the workshop chat—do not type a shortened address like `enterprise.gemini.google.com` without your company ID path, which displays a Page Not Found error. If multiple Google accounts share one browser profile, use the matching account slot such as `?authuser=N` or a clean work profile to avoid HTTP 404 errors)
**Last updated:** December 23, 2026

## Before you start: practice files and quick troubleshooting

**No connectors yet or joined late? 30-second start:** Open your company sign-in link from the meeting chat, keep four local practice files handy (`q4_operational_priorities_plan.pdf`, `customer_escalation_sla_policy.pdf`, `sample_rfp_cymbal_retail.pdf`, and `variance_sample.xlsx`) plus the two backup `.zip` Skills, **skip** Lab 0's `workshop-seed-data.zip` seeder, and follow the **Fallback** bullets in Labs 0, 2, 3, 4, 5, and 6.

Download the practice files shared by your facilitator (from the companion `starter_pack/` folder) to your computer before Lab 0 so they are ready when needed:

* **Do not unzip `.zip` archives:** Keep `workshop-seed-data.zip`, `exec-meeting-prep.zip`, and `variance-action-check.zip` compressed as `.zip` files when uploading them into Gemini (on Windows, **do not select Extract All**; if your browser auto-unzips downloads, re-download or ask your facilitator for the intact `.zip`).
* **Keep two handy companion sheets open:** Download the one-page [Gemini attendee quick-reference card](attendee_quick_reference.md) (printable PDF in `starter_pack/attendee_quick_reference.pdf`) for desk use after Day 1, and open [Role-based prompt swap pack](starter_pack/role_prompt_pack.md) (paired with five ready-to-upload department Excel workbooks under `starter_pack/role_workbooks/`) if you want Finance, Sales, Human Resources, Legal, or IT Operations scenarios in Labs 2, 3, and 5.
* **Use non-sensitive, unencrypted data only:** Pick non-sensitive emails, meetings, and documents during December pilot workshops (on Microsoft 365, avoid files with restricted encryption labels such as encrypted Microsoft Purview sensitivity labels), or use the synthetic practice files in `starter_pack/`.

If a step stalls or fails during a lab, use these quick fixes:

* **Gemini asks a clarifying question:** Reply with a one-sentence answer and let it continue.
* **A task stalls for more than two minutes:** Select **New** in the main navigation menu and retry the request.
* **You fall behind in Lab 3 or Lab 5:** Open **Customize > Skills > + Add skill > Upload** and upload `exec-meeting-prep.zip` or `variance-action-check.zip` from `starter_pack/backup_skills/` to catch up in 15 seconds.
* **Local file upload is blocked by browser policy:**
  * **Connected users (Google Workspace or Microsoft 365):** Ask your facilitator for the shared Google Drive or SharePoint copy of the practice files and refer to them by file name in Labs 0 through 5 (in Lab 6 Projects, select **Add files > Google Drive** or **Add files > Microsoft 365**; in Gemini Notebook on Microsoft 365, use **Copied text**).
  * **Zero-Connector Fallback users:** Open each practice PDF, press `Ctrl+A` then `Ctrl+C` (or `Cmd+A` then `Cmd+C` on Mac) to copy its text, paste it directly into the prompt (Labs 2, 3, and 5), choose **Add text** in Lab 6 Projects, choose **Copied text** in Gemini Notebook, and use **Customize > Skills > + Add skill > Create manually** if `.zip` uploads are blocked.

## Shift from chatbots to an autonomous digital worker

A chatbot gives you an answer. Gemini gives you a result.

In this hands-on workshop, you move past turn-by-turn prompts and delegate real multi-step work to **Gemini**, your single universal personal agent. Instead of copying and pasting text across browser tabs, you connect your daily productivity suite, teach Gemini how you prefer to work, hand off full objectives that keep running in an isolated cloud workspace even after you close your laptop, package repeatable processes into reusable **Skills**, automate recurring deliverables with **Scheduled Tasks**, and verify built-in **human approval controls**.

Every task in Gemini follows four consistent steps:

1. **Describe the objective:** State the outcome you want, reference your connected apps or files, and run a Skill when applicable.
2. **Gemini plans and executes:** Gemini breaks the objective into steps, reads your connected tools using your existing permissions, and runs exact verified calculations inside an isolated cloud workspace that has no access to your passwords or sign-in credentials.
3. **You stay in control:** Steer the task mid-flight, or review and approve or deny high-consequence actions when Gemini pauses for your approval.
4. **Collect finished work:** Preview, refine, or download editable Google Workspace documents, Microsoft Office files (`.docx`, `.xlsx`, `.pptx`), PDFs, or interactive web dashboards (HTML).

## Choose your productivity track

Every core lab supports two universal workplace environments, plus a zero-connector upload fallback if your workspace connectors aren't active yet:

* **Track A (Google Workspace):** Uses Gmail, Google Calendar, Google Drive, Google Docs, Google Sheets, Google Slides, and Google Chat.
* **Track B (Microsoft 365):** Uses Outlook, Microsoft Calendar, OneDrive, SharePoint Online, Microsoft Teams, and editable Word and Excel deliverables.
* **Fallback (No Connectors Yet):** Uses built-in Web Search and local file uploads (or pasted text) so every attendee completes every lab even in a restricted environment.

## Lab 0: Connect your workspace and verify access (10 minutes)

**Goal:** Sign in cleanly, verify your connected productivity tools (or local file upload), and confirm Gemini reads your live workspace context.

Follow these steps to connect and verify your workspace:

1. Open your company's exact Gemini sign-in link in a Chrome or Edge for Business window signed in only to your work account (mixing personal and work accounts in one browser profile can trigger HTTP 404 `Page not found` errors unless you open the matching `?authuser=N` account slot). Use Gemini on web, not the desktop app.
2. **Complete the first-time onboarding wizard (new users):** When signing in for the first time, select **Get started**, choose your department and role, review **Connected by default** (BigQuery and seven Google Workspace apps), optionally connect **Microsoft 365** under **More apps** on Track B, and continue to **Go to Gemini**.
3. In the main navigation menu, select **Customize > Connectors**.
4. Connect your base suite:
   * **Track A (Google Workspace):** Confirm **Google Drive**, **Google Docs**, **Google Sheets**, **Google Slides**, **Gmail**, **Google Calendar**, and **Google Chat** appear as **Connected** (on Google Workspace accounts they connect automatically).
   * **Track B (Microsoft 365):** Select **Connect** on **Microsoft 365** and complete your normal Microsoft work sign-in to authorize Outlook, Calendar, OneDrive, SharePoint, and Teams. *(Tip for brand-new test accounts: if OneDrive reports `mysite not found`, open OneDrive once in a separate browser tab for 30 seconds to initialize it.)*
   * **Fallback (No Connectors Yet):** Start a **New** task, select the **+** button in the prompt bar, and confirm both **Web Search** and **Upload files** are available (test-attach `variance_sample.xlsx` or one PDF from `starter_pack/` so any corporate upload block surfaces immediately).

After connecting your apps under **Customize > Connectors**, you can also select the **+** button in any prompt bar to inspect or toggle **Connectors** for that task. The following screenshots show the prompt-bar **Connectors** menu, a connected Track A Google Workspace suite, and the **Customize > Connectors > Connected** confirmation view showing **Microsoft 365** alongside other connected tools:

![Gemini task prompt bar expanded from the plus icon highlighting the Connectors menu item](images/12_ui_toggle_connectors.png)

![Gemini Connectors panel showing seven Google Workspace apps connected: Google Drive, Docs, Sheets, Slides, Gmail, Calendar, and Chat](images/13_ui_workspace_connected.png)

![Gemini Customize Connectors Connected view showing Microsoft 365 verified connected alongside Google Workspace and optional enterprise connectors](images/33_ui_m365_connected.png)

4. Select **New** in the main navigation menu and run a quick read-only test:
   * **Track A prompt:** `Check my Google Calendar for the next five business days and list the three most recently modified files in my Google Drive. Do not send or modify anything.`
   * **Track B prompt:** `Check my Outlook Calendar for the next five business days and list the three most recently modified files in my OneDrive or SharePoint. Do not send or modify anything.`
   * **Fallback prompt:** `Search the web for the three biggest operational priorities in my industry for 2027 and present them in a concise table with source links.`

**Ready to continue?** If your connected account already has real emails and files—or if you are on the **Zero-Connector Fallback** track—skip the optional seeder below and jump straight to **Lab 1**.

### Optional: seed a practice folder on empty accounts (three to four minutes)

**Zero-Connector Fallback attendees: skip this optional section.** Use the pre-built synthetic PDFs in `starter_pack/` instead. Run this section only if your connected Track A or Track B test account has an empty inbox, calendar, and cloud storage folder.

1. In the main navigation menu, select **Customize > Skills**, select **+ Add skill**, and choose one of these two installation paths:
   * **Upload path (fastest):** Select **Upload**, choose `workshop-seed-data.zip` from `starter_pack/` (do not unzip it), and select **Continue**. Wait about 15 seconds for the automated safety scan to finish and activate the skill automatically.
   * **Manual fallback path:** Select **Create manually**, enter `workshop-seed-data` in **Name**, enter `Populate a synthetic Gemini Workshop Sandbox folder with four realistic corporate documents and sample emails for Day 1 hands-on exercises.` in **Description**, paste the following instructions into **Instructions**, and select **Create**:

```markdown
# Workshop seed data generator

When invoked, execute the following steps:
1. Create a folder named `Gemini Workshop Sandbox` in the user's connected cloud storage (Google Drive, OneDrive, or an authorized SharePoint pilot library; if no cloud storage connector is enabled, generate downloadable files directly).
2. Create four realistic synthetic business files inside that folder:
   - `Q4_Operational_Priorities_Plan.docx` (three goals, owners, target dates, and two budget constraints)
   - `Customer_Escalation_SLA_Policy.docx` (Priority 1, Priority 2, and Priority 3 escalation rules and response windows)
   - `Weekly_Leadership_Sync_Agenda_Next_Seven_Days.docx` (four agenda topics, decision owners, and three open blockers)
   - `Regional_Performance_Summary.csv` (five regions with synthetic target revenue, actual revenue, and owner email addresses using `@example.com`)
3. Never use real customer or employee data—mark every file clearly at the top as `Synthetic workshop data: for training use only`.
4. Return a summary table listing every file created and its location.
```

2. Confirm `workshop-seed-data` appears under **Installed > Active**, open the skill, and select **Use now**—or start a **New** task and either pick `workshop-seed-data` from the `/` menu followed by `Populate my Gemini Workshop Sandbox folder.`, or paste this complete prompt directly without picking from `/` first:
   `Run /workshop-seed-data to populate my Gemini Workshop Sandbox folder.`
3. **Approval tip (important for Lab 5):** If one or more permission cards appear while creating the folder and four files, inspect the details and select **Allow once**—**never select `Always allow`**, or future approval checks in Lab 5 will auto-approve without pausing. Wait about 90 seconds for Gemini to create all four files and return interactive **Open** cards.

**Checkpoint:** Your base connectors show **Connected** and Gemini returns accurate context from your live calendar and files (or lists all four files in **Gemini Workshop Sandbox**)—or, on the Fallback track, Gemini returns a sourced 2027 industry priorities table via Web Search and local file upload works cleanly.

## Lab 1: Teach persistent Memory (10 minutes)

**Goal:** Replace repeated prompt boilerplate by teaching Gemini persistent standing preferences, inspecting **Memory logs**, and proving cross-task recall.

Gemini maintains persistent, cloud-synced memory across sessions and devices. Explicit rules you state save immediately, while background consolidation keeps your working profile current without manual upkeep. You stay in full control to view, edit, or delete individual entries.

Complete these steps to configure and test persistent Memory:

1. In the main navigation menu, select **Customize > Memory**.
2. On the **Control** tab, confirm **Memory** is toggled **On**, then open the **Memory logs** tab to inspect your saved preference notes (such as `preferences.md` under **Files**; core system files display as read-only). Note the **Import with Gemini** option for bringing over prior instructions from another AI assistant.
3. Select **New** to start a fresh task and introduce your role and standing rules (customize the bracketed details for your job; for `[Manager Name and Email]`, enter your manager's name and email or your own name and email so practice drafts address only yourself):

```markdown
Hi Gemini. I am [Your Name], [Your Role] on the [Your Team] team, reporting to [Manager Name and Email]. Please remember these standing preferences for all my briefings and reports:
1. Lead with a summary table before any prose paragraphs.
2. Express all currency figures in USD with comma separators (for example, $141,000.00).
3. Flag any metric or timeline slipping by more than 10% in bold.
4. Keep executive summaries to five bullets or fewer.
```

4. Verify what Gemini recorded by asking: `What do you know about my role and how I prefer my reports formatted?` *(Note: Saving standing preferences to Memory can trigger a diff-style **Not now / Allow** approval card showing the model-provided reason even when connector defaults are set to Allow. Review the proposed line and select **Allow**.)*
5. Update one preference in plain English: `Change of plan: keep executive summaries to three bullets maximum instead of five.` Notice the **Memory updated** label attached to Gemini's reply, which expands to show your updated preference file.
6. Open **Customize > Memory > Memory logs** and verify that your updated three-bullet rule appears in your preference file:

![Gemini Customize Memory logs screen showing editable preference entries with standing report formatting, currency formatting, and workflow rules](images/14_ui_memory_logs.png)

7. Start a brand-new task (**New**) and ask: `What is my maximum bullet count for executive summaries, and how should you format dollar figures?`

**Checkpoint:** The brand-new task recalls **three bullets maximum** and **USD with comma separators** without any reminder, and your saved entries appear in **Memory logs**. **Rule of thumb:** Store only personal style and workflow preferences in **Memory**—keep static company policies, org charts, and VIP lists in a versioned Google Drive or SharePoint document so they never go stale or drift.

## Lab 2: Run background executive meeting prep (20 minutes)

**Goal:** Delegate an end-to-end, cross-source executive briefing, prove background cloud execution by leaving the task mid-run, steer the task live, find your Task ID for IT support, and collect an editable deliverable.

### Frame objectives instead of turn-by-turn prompts

When delegating to Gemini, replace long chatbot scripts with four clear elements:

* **Objective:** The finished business outcome you want returned.
* **Sources and connectors:** Which apps, folders, emails, or uploaded files to read.
* **Constraints and approval rules:** Guardrails such as "draft only, do not send" or "cite every source."
* **Deliverable format:** Editable Google Doc, Word `.docx`, Excel `.xlsx`, PDF, or interactive web dashboard (HTML).

### Run the executive meeting prep task

Follow these steps to execute and steer a background task (pick a **non-sensitive, unencrypted** upcoming meeting, or delete the bracketed option that doesn't apply to you; if a permission card appears before creating a draft, always select **Allow once**, never **Always allow**):

1. Select **New** to open a fresh task and run the prompt matching your track (replace the `[CHOOSE ONE]` bracket with the single option that fits your account; if a permission card appears before creating a draft, always select **Allow once**, never **Always allow**):
   * **Track A (Google Workspace):**
     `Prepare an executive meeting briefing for [CHOOSE ONE: my upcoming non-sensitive meeting this week | the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder]. Cross-reference relevant Gmail threads, Google Chat updates, Calendar details, and Drive documents (disambiguate attendees by full email, confirm time zones, and ignore canceled invites). If any source fails to load, print a warning banner at the top rather than skipping it silently. Apply my saved report preferences, surface open risks and decisions needed, save the finished briefing as a new Google Doc named "Executive Briefing - Draft," and prepare an unsent Gmail draft to my manager summarizing the key takeaways. Do not send the email.`
   * **Track B (Microsoft 365):**
     `Prepare an executive meeting briefing for [CHOOSE ONE: my upcoming non-sensitive meeting this week | the Q4 Operational Priorities review in my "Gemini Workshop Sandbox" folder]. Cross-reference relevant Outlook emails, Microsoft Teams messages, Calendar details, and OneDrive or SharePoint documents (disambiguate attendees by full email, confirm time zones, and ignore canceled invites). If any source fails to load, print a warning banner at the top rather than skipping it silently. Apply my saved report preferences, surface open risks and decisions needed, generate a downloadable editable Word (.docx) document named "Executive Briefing - Draft," and prepare an unsent Outlook draft to my manager summarizing the key takeaways. Do not send the email.`
   * **Fallback (No Connectors Yet):** Select the **+** button in the prompt bar, choose **Upload files**, attach `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf` from `starter_pack/`, then enter:
     `Analyze the attached documents alongside generic public market context (do not search internal codenames, client names, or non-public financials online) to build an Executive Briefing for leadership. Apply my saved report preferences, separate internal file findings from external web facts, note any conflicting or missing evidence, identify three top risks and concrete decisions needed, produce a downloadable Word (.docx) report plus a one-page self-contained interactive HTML executive dashboard, and output a short copy-pasteable summary email block in chat labeled UNSENT DRAFT.`
2. **Verify background cloud execution:** While Gemini is planning and pulling data, open **Customize > Connectors** in the main navigation menu, wait 10 seconds, then reopen your running task from **Tasks** or directly from **Recents** (which displays an active progress indicator). Execution continues uninterrupted in your cloud workspace.
   * **Optional mobile check (two minutes):** Only if your IT team has pre-approved and deployed the **Gemini** mobile app via Intune or mobile device management (MDM) with single sign-on enabled, open **Tasks** on your phone while the job runs to confirm your live cloud task and Memory stay synchronized across web and mobile (otherwise skip).
3. **Steer the task live:** Send a follow-up steering instruction in the same task (it is completely fine if Gemini already finished Step 1 while you checked Connectors—just send this follow-up in the same conversation):
   `Add a short "Open Questions for Stakeholders" section with three concrete questions tied directly to the risks you found, and update the draft document.`
4. **Find your Task ID for IT support:** After Gemini's completed response, select **More actions (`...`) > Show diagnostic info**. Review the **Task state**, **Task ID**, **Agent ID**, and **Project number**, and note the **Copy info** button for support escalations.
5. Select **Open** on the generated document card inside Gemini's reply to inspect it side-by-side in **Canvas** (**Track A:** opens as a live editable Google Doc saved inside your `My Drive` alongside an auto-created `Agents` folder; **Track B:** opens as a Word `.docx` preview with inline annotation comments—select **Open in new tab** or **Close canvas** as needed), download any `.docx` or HTML deliverables, and verify your email sits unsent (**Track A and Track B:** open your Gmail or Outlook **Drafts** folder; **Fallback:** inspect the `UNSENT DRAFT` block in chat). **Attachment note (Track B):** Session-generated files live in an isolated `/workspace/deliverables/` workspace that does not carry across separate tasks; if you attach a file to an email draft in a later task, store it in OneDrive or SharePoint or re-upload it.

**Checkpoint:** Your finished deliverable applies your Lab 1 Memory preferences (table before prose, three-bullet summary), cites real source files or messages (or your two uploaded PDFs and Web Search sources on Fallback), survived leaving the task mid-run, and left your summary email strictly unsent.

## Lab 3: Extract, refine, and share a reusable Skill (20 minutes)

**Goal:** Package a successful workflow directly from conversation into a portable **Skill**, refine it manually, run it in a new task with `/`, export it to share with teammates, and tour curated Skills and Plugins.

Skills replace long prompts you previously copied and pasted every week. They store plain-English rules, templates, and optional helper files in a portable bundle that you can reuse, refine, and share with teammates. (If you fall behind during the workshop, upload `starter_pack/backup_skills/exec-meeting-prep.zip` under **Customize > Skills > + Add skill > Upload** to jump straight to Step 4.)

Complete these steps to extract, edit, run, and share your custom Skill:

1. Stay inside your completed **Lab 2** task and enter:

```markdown
Turn the exact workflow we just completed into a reusable skill named "exec-meeting-prep". It should take a meeting name or topic as an optional input (defaulting to my next priority meeting), gather context across my connected email, chat, calendar, and documents (or attached files and Web Search if no connectors are active), apply my saved formatting rules, generate a structured briefing document with an Open Questions section, and prepare an unsent summary email draft in Gmail or Outlook (or output a copy-pasteable UNSENT DRAFT block in chat if no email connector is enabled) without ever sending it automatically.
```

2. On the in-chat `exec-meeting-prep` card, select **Preview** to inspect the draft or select **Save skill** (or **Create skill**) directly. Wait 25 to 30 seconds for the automated safety scan spinner to finish before navigating away so the skill activates cleanly.
3. In the main navigation menu, select **Customize > Skills**. Locate `exec-meeting-prep` under **Installed > Active** (check **Discover > Created by you** if it isn't yet installed; if inactive, open it and toggle it **Active**):

![Gemini Customize Skills catalog showing the Add skill button, Discover and Installed filters, and active reusable user skills](images/15_ui_skills_library.png)

4. Open `exec-meeting-prep` and select the **Files** tab to read the plain-English instructions Gemini wrote for you.
5. Select **More options (`...`) > Edit manually** to open the **Name**, **Description**, **Instructions**, and **Add files** editor. Add one custom rule under output formatting (for example, `Always include a "Pre-Read Links" table at the bottom listing every source document or thread referenced.`), then select **Save** and wait about 10 seconds for the `Skill saved.` confirmation.
6. Start a **New** task and run your Skill—either type `/` and pick `exec-meeting-prep` from the Skills menu (or select **Use now** from the Skill detail dialog), or paste one of the complete prompts below directly without picking from `/` first (avoid typing `/exec-meeting-prep` twice). If a permission card appears for drafting an email, select **Allow** or **Allow once** (never **Always allow**):
   * **Track A and Track B prompt:** `Run /exec-meeting-prep for [CHOOSE ONE: next week's leadership sync | Q4 Operational Priorities].`
   * **Fallback prompt:** Select **+ > Upload files**, attach `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf` from `starter_pack/`, then enter: `Run /exec-meeting-prep for the Q4 Operational Priorities review using the attached documents.`
7. **Export and share a Skill with teammates:** Open your Skill under **Customize > Skills** and select **More options (`...`) > Download** to export a portable `.zip` archive. Share that `.zip` through Google Drive, OneDrive, or SharePoint links (avoid sending `.zip` files as email attachments, which corporate email security filters may quarantine) so teammates can import it under **Customize > Skills > + Add skill > Upload** (or update an existing Skill in place via **More options (`...`) > Replace skill**). As of December 2026 general availability (GA), Skills share teammate-to-teammate via `.zip` export and upload; organization administrators review, disable, or delete active skills in Gemini Admin Console under **Library > Skills**:

![Gemini Skill detail modal with the More options menu open highlighting Use now, Edit with Gemini, Edit manually, Download, Replace skill, Deactivate, and Delete](images/32_ui_skill_download_share.png)

8. **Tour curated Skills and Plugins:** Open **Customize > Skills** and **Customize > Plugins** to inspect Google-curated skills and ready-to-use partner bundles (pre-packaged connectors, skills, and starter prompts for systems such as Salesforce, Atlassian, Slack, and ServiceNow).

**Note:** On newly provisioned or test environments, **Customize > Plugins** displays `No plugins are available` until an administrator enables partner plugins in Gemini Admin Console.

**Checkpoint:** Your fresh task runs `/exec-meeting-prep` in a single prompt, skips repeated explanations, includes the new **Pre-Read Links** table from your manual edit, and exports cleanly as a shareable `.zip` archive.

## Break and catch-up buffer (10 minutes)

Take a 10-minute stretch break before Lab 4. If you fell behind during Lab 3, upload `starter_pack/backup_skills/exec-meeting-prep.zip` under **Customize > Skills > + Add skill > Upload** (or ask your facilitator for assistance) so everyone starts Lab 4 together.

## Lab 4: Automate recurring work with Scheduled Tasks (10 minutes)

**Goal:** Automate a recurring operational routine using **Scheduled Tasks**, edit its **Plan**, and run an immediate test preview.

Scheduled Tasks run automatically in the cloud on hourly, daily, weekly, or monthly cadences, even when your laptop is closed, while enforcing the same connectors, permissions, and human approval policies. Scheduling heavy morning briefings ahead of work hours (for example, 6:30 AM local) lets the finished brief open in seconds instead of waiting 45 to 60 seconds for live checks; pair it with a 10-second 9 AM prompt (`Check for anything urgent since 6:30 AM`) to catch fresh messages.

Follow these steps to set your time zone, create a schedule, edit its Plan, and preview the output:

1. **Set your time zone once:** Open **Settings > Personal > Timezone** in the main navigation menu and choose your local time zone from the dropdown. (If you prefer to include a city time zone directly in your request, use standard city format: `America/New_York` for Eastern, `America/Chicago` for Central, `America/Denver` for Mountain, `America/Los_Angeles` for Pacific, or `Europe/London` for United Kingdom.)
2. Select **New** and enter a plain-English schedule request matching your track (replace `[America/New_York — replace with your time zone]` with your local city time zone from Step 1):
   * **Track A (Google Workspace):** `Every Monday at 8 AM [America/New_York — replace with your time zone], scan my Google Calendar for the week ahead and my unread Gmail threads from the past three days, and prepare a prioritized Weekly Kickoff Brief with top three actions.`
   * **Track B (Microsoft 365):** `Every Monday at 8 AM [America/New_York — replace with your time zone], scan my Outlook Calendar for the week ahead and my unread Outlook emails from the past three days, and prepare a prioritized Weekly Kickoff Brief with top three actions.`
   * **Fallback:** `Every Monday at 8 AM [America/New_York — replace with your time zone], search the web for major news and regulatory updates affecting my industry over the past seven days, and prepare a three-bullet Weekly Market Brief with source links.`
3. In the main navigation menu, select **Scheduled** and locate your new Weekly Kickoff Brief (or Weekly Market Brief) schedule. Writing a time like `"6:30 AM weekdays"` inside a regular prompt does not register a schedule unless it appears here. Note the **+ New scheduled task** button (which now opens a guided conversational prompt rather than a static form modal) and six built-in starter templates (**Try one of these**: `Inbox + calendar brief`, `Weekly review`, `Research digest`, `Inbox triage`, `Monthly recap`, and `Meeting follow-ups`; Track B users testing starter templates should confirm Outlook and Teams are named in the Plan).
4. Open the row's **More options (`...`)** menu to inspect **View details**, **Edit with Gemini**, **Pause**, and **Delete** (or select your scheduled task to review its **Plan**, **Model**, **Frequency**, and **Run history**). Append one instruction to the **Plan** (`Also flag any scheduling conflicts or back-to-back meetings exceeding three hours.` for Workspace or Microsoft 365, or `Also highlight one competitor announcement.` for Fallback), and save.
5. **Trigger an immediate test preview:** Open the schedule from **Scheduled**, scroll to its conversation box at the bottom of the screen, and enter a one-time preview prompt so you don't have to wait until Monday:
   `Run a one-time test execution of this [CHOOSE ONE: Weekly Kickoff Brief | Weekly Market Brief] right now so I can preview the output.`

**Note:** Active Scheduled Tasks pause automatically if you do not open an interactive Gemini session for 14 days, and resume automatically the next time you sign in.

**Checkpoint:** Your modified schedule appears under **Scheduled** with the updated **Plan**, and your one-time test prompt returns a grounded briefing immediately.

## Lab 5: Verify exact calculations and approval gates (20 minutes)

**Goal:** Verify that Gemini executes exact spreadsheet calculations instead of estimating text (zero coding required) and test **Not now** (or **Deny**), refine, and **Allow** (or **Allow once**) approval gates before creating any email draft.

Standard AI chatbots can miscalculate sales revenue, forecasts, staffing counts, or vendor metrics because they predict text instead of running exact formulas. When you ask Gemini in plain English to use **exact verified calculations**, Gemini runs code-based decimal calculations in an isolated cloud workspace, produces an editable spreadsheet and interactive key performance indicator (KPI) dashboard, and pauses for your review before drafting outreach. Always verify calculation outputs before relying on them for financial reporting, or pin a team-reviewed script inside your Skill.

Teams across every department use this two-step pattern (verify the numbers first, approve the action second) for everyday work:

* **Finance and Accounting:** Flag regional revenue or forecast gaps exceeding 10% and draft department owner follow-ups.
* **Sales and Revenue Operations:** Verify quarterly quota attainment and pipeline coverage by territory without manual spreadsheet formulas.
* **Human Resources and People Operations:** Audit headcount plans, overtime limits, or training completion rates across locations.
* **Operations and Supply Chain:** Identify late-delivery rates or inventory shortfalls exceeding policy thresholds and draft supplier check-ins.

Complete these steps to verify exact calculations and approval gates (no programming knowledge needed):

1. Locate `starter_pack/variance_sample.xlsx` on your computer (a five-row synthetic **quarterly regional sales revenue** Excel workbook; `variance_sample.csv` is also included, or paste the following table directly into your prompt):

| Region | Category | Target revenue (USD) | Actual revenue (USD) | Owner email |
| :--- | :--- | :--- | :--- | :--- |
| North | Enterprise | \$420,000 | \$465,000 | `north-lead@example.com` |
| Central | Enterprise | \$380,000 | \$312,000 | `central-lead@example.com` |
| West | MidMarket | \$290,000 | \$248,000 | `west-lead@example.com` |
| North | MidMarket | \$210,000 | \$224,500 | `north-lead@example.com` |
| Central | MidMarket | \$195,000 | \$164,000 | `central-lead@example.com` |

2. Start a **New** task and ask Gemini in plain English to create a reusable two-phase Skill (for a faster path if short on time, open **Customize > Skills > + Add skill > Upload**, select `starter_pack/backup_skills/variance-action-check.zip`, and jump directly to Step 3):

```markdown
Create a reusable skill named "variance-action-check".
Phase 1: Read the provided quarterly regional sales revenue spreadsheet (.xlsx or .csv). Use exact decimal calculations (never estimate in prose, showing exact dollars and cents) to compute the exact dollar difference and percentage difference for every row, flag every row more than 10% below target, output a clear summary table with the exact total flagged shortfall, and generate both a formatted spreadsheet report (variance_report.xlsx for Microsoft 365 or Fallback, or a Google Sheet for Workspace) and an interactive single-page HTML KPI dashboard named "variance_kpi_dashboard.html".
Phase 2: Stop and ask for my explicit approval showing the total flagged shortfall and affected leads before creating any email draft. Only after approval, create an unsent email draft in Gmail or Outlook—or, if no email connector is enabled, generate a downloadable email draft file (.eml) and a copy-pasteable UNSENT DRAFT text block in chat. Never send automatically.
```

3. Select **Save skill** (or **Create skill**) on the inline card, wait 25 to 30 seconds for the automated safety scan spinner to finish before navigating away, and confirm `variance-action-check` is active under **Customize > Skills**. Start a **New** task, select the **+** button in the prompt bar, choose **Upload files**, attach `variance_sample.xlsx` from your computer, and enter:
   `Run /variance-action-check on this quarterly regional sales revenue spreadsheet.`
4. **Inspect verified calculations and the live KPI dashboard:** Confirm Gemini reports the exact total flagged shortfall (`-$141,000.00` across three flagged rows), creates both the formatted spreadsheet and `variance_kpi_dashboard.html`, and stops cleanly at Phase 2 without creating any email draft. Select **Open** on `variance_kpi_dashboard.html` to inspect the interactive charts and filter buttons side-by-side in **Canvas** (Canvas requires self-contained HTML with inline styles, scripts, and charts—external font or chart CDNs are blocked; for branded slide decks, reuse `.pptx` templates rather than `.potx`):

![Gemini Canvas displaying the generated Quarterly Variance KPI Dashboard alongside the Phase 2 human approval pause showing exact $141,000.00 shortfall and zero drafts created](images/31_ui_variance_kpi_dashboard.png)

5. **Test the reject and refine path:** On Track A or Track B, open your Gmail or Outlook **Drafts** folder in another tab to confirm zero drafts were created (on Fallback, verify zero `.eml` files or draft blocks were created). Depending on your organization's connector policy in Gemini Admin Console, Gemini pauses either at the Skill's **Phase 2 Approval Gate** in chat or with a built-in **Agent needs your permission** approval card (**Not now** and **Allow** on third-party apps such as Microsoft 365, or **Deny** and **Allow once** on Google Workspace apps—built-in permission cards appear automatically once IT sets Gmail or Outlook draft creation to `Ask`). Reject the initial outreach (select **Not now** or **Deny** if a permission card appears) and reply:
   `Do not create the draft yet. Exclude the MidMarket category from outreach and re-run Phase 1 and Phase 2.`

The following screenshot shows an authentic built-in **Agent needs your permission** approval card for creating an Outlook email draft (governed by your IT team's `Ask` policy), previewing the exact draft subject, recipient count, importance, and message content alongside **Not now** and **Allow** controls:

![Gemini Agent needs your permission approval card for a Microsoft 365 Outlook draft showing subject Action Required Q4 Variance Mitigation Plan Central Enterprise and Not now and Allow buttons](images/16_ui_hitl_approval_card.png)

6. **Test the approve path:** Review the updated summary table (only Central Enterprise at `-$68,000.00` and `-17.89%` remains flagged, and `west-lead@example.com` is removed) and confirm zero drafts still exist. Reply to confirm Phase 2 (and select **Allow** or **Allow once** if a permission card appears—never **Always allow**), then confirm the exact verified numbers appear in your updated spreadsheet and in the single unsent draft (**Track A and Track B:** Gmail or Outlook Drafts folder; **Fallback:** downloadable `.eml` file and `UNSENT DRAFT` block in chat) addressed solely to `central-lead@example.com`.

**Role-swap option:** Teams running a department scenario from [Role-based prompt swap pack](starter_pack/role_prompt_pack.md) can upload the matching `.xlsx` workbook from `starter_pack/role_workbooks/` (or paste its Markdown table under strict browser upload policies) and follow the same Phase 1 and Phase 2 reject-and-refine loop. The following screenshot shows the Finance cost-center swap verifying an exact `+$95,400.00` combined overrun across three flagged cost centers and pausing cleanly at Phase 2 with zero drafts created (excluding `CC-522` recomputes `+$66,150.00`):

![Gemini Finance role swap output showing exact $95,400.00 combined overrun across CC-104, CC-211, and CC-522 with Phase 2 approval stop and zero email drafts created](images/40_ui_finance_role_swap.png)

**For analysts, developers, and security reviewers:** Behind the scenes, Gemini performs exact decimal calculations inside an isolated cloud sandbox that holds zero user credentials. See the **Technical addendum** in [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) to inspect the pre-built reference calculation script (`scripts/compute_variance.py`, bundled inside `starter_pack/backup_skills/variance-action-check.zip`) and how Gemini isolates code execution from your credentials.

**Checkpoint:** Gemini computes exact variance figures (`-$68,000.00` and `-17.89%` for Central Enterprise on synthetic sample data) with zero coding required, rejecting Phase 2 blocks draft creation cleanly, and confirming Phase 2 (selecting **Allow** or **Allow once** when prompted) creates a single unsent draft accurately.

## Lab 6: Organize files in a Project and run parallel work (15 minutes)

**Goal:** Group persistent reference files inside a **Project** and watch Gemini work on multiple departmental deliverables in parallel instead of one at a time.

Personal **Projects** keep related tasks and shared reference files (uploaded from your computer, pasted as text, or linked directly from **Google Drive** or **Microsoft 365**) in one workspace so you don't re-upload background documents across tasks.

Follow these steps to create a Project and launch parallel work:

1. In the main navigation menu, select **+** (**New project**) beside **Projects** (or select **Projects > + New project**). Enter `2027 Strategic Planning` (or an active initiative you plan to keep, since Projects are renamed rather than deleted in the web app) and select **Create project**.
2. Open the **Files** tab inside your Project, select **Add files**, and attach two to three reference files using **Upload files**, **Google Drive**, **Microsoft 365**, or **Add text** (if you are practicing with the synthetic PDFs on Microsoft 365 or Fallback, select **Upload files** to attach `q4_operational_priorities_plan.pdf` and `customer_escalation_sla_policy.pdf` from `starter_pack/`, or select **Add text** if corporate browser policy blocks local uploads):

![Gemini Project Files tab with the Add files menu expanded showing Upload files, Google Drive, Microsoft 365, and Add text options](images/35_ui_project_add_files.png)
3. Switch back to the **Tasks** tab inside the Project and launch a parallel multi-brief objective:

```markdown
Using our Project reference files and generic public web context (never put internal codenames, client names, or non-public financials in web queries), work in parallel (three to five parallel helper tasks maximum) to create three concise one-page briefs (one each for Operations, Finance, and Customer Success) detailing: (1) top three impacts from our plan, (2) biggest execution risk, and (3) one concrete Day 30 milestone. Separate internal file facts from external web sources, add a "Conflicting or Missing Evidence" section (and lead recurring briefs with "What changed since last run"), and return a single master comparison table linking or summarizing all three briefs.
```

4. While the task runs (or after it completes), select **Show summary** to inspect the task summary panel. Expand **Subagents** (the helper tasks Gemini ran at the same time; keep fan-out to three to five parallel runs inside the 10-active-task-per-agent limit, since parent tasks, helper runs, retries, and open approval cards all count) to inspect each parallel run with **Open run** cards, alongside **Context** (**Files** and **Web** sources), **Output**, and **Skills & apps**:

![Gemini Task details summary panel showing parallel subtask execution checklist and Subagents counter alongside live generated briefs](images/17_ui_parallel_subagents.png)

5. Review the rolled-up master comparison table once all three parallel briefs complete.

**Checkpoint:** Your Project holds shared reference files across tasks, **Show summary > Subagents** displays three parallel helper runs, and Gemini synthesizes all three departmental briefs into one master table.

## Closeout sprint: research curated sources in Gemini Notebook (15 minutes)

When you need answers grounded in a curated set of trusted documents (with interactive inline passage citations and podcast-style briefings), use **Gemini Notebook for business** inside Gemini on web. Always verify citations against the linked source passage before sharing formal findings.

**Availability note:** If **Gemini Notebook** is absent from both the main navigation menu and **Customize navigation** in your tenant, skip this closeout sprint and proceed directly to **Lab 7** cleanup (tenant admin controls remain pending).

Complete these steps to build a source-grounded notebook during the first 15 minutes of the closeout block:

1. In the main navigation menu, select **Gemini Notebook** (if it is tucked under an overflow link such as **1 more**, select that link first), then select **+ New notebook**.
2. Add two to three dense reference documents using **Upload files**, **Drive**, **Websites**, or **Copied text** (Microsoft 365 and Zero-Connector Fallback users: choose **Upload files** to attach `sample_rfp_cymbal_retail.pdf` and `customer_escalation_sla_policy.pdf` from `starter_pack/`, or choose **Copied text** if local upload is blocked).
3. Ask a targeted synthesis prompt: `Summarize the mandatory evaluation criteria, key deadlines, and any capability gaps across these sources.`
4. Select any inline citation number to jump straight to the exact source passage.
5. In the **Studio** panel, explore all eight built-in synthesis outputs (**Audio Overview**, **Video Overview**, **Slide Deck**, **Mind Map**, **Reports**, **Flashcards**, **Quiz**, and **Infographic**)—generate a **Mind Map**, customize an **Audio Overview** focused on executive risks (you can keep working while it renders), and open **Reports** to create a Briefing Doc or FAQ:

![Gemini Notebook for business Studio panel displaying Audio Overview, Slide Deck, Video Overview, Mind Map, Reports, Flashcards, Quiz, and Infographic options](images/19_ui_notebook_studio.png)

**Checkpoint:** Your Notebook answers questions with clickable inline source citations, creates at least one **Studio** deliverable (such as a **Mind Map** or **Audio Overview**), and accurately flags Q1 2027 compliance items from the sample RFP as future roadmap targets rather than December general availability capabilities.

## Lab 7: Clean up resources and bookmark ongoing support (10 minutes)

Leave your workspace tidy at the end of the workshop and confirm where to go for help after Day 1.

1. **Remove practice schedules:** Open **Scheduled**, select your Lab 4 test schedule, choose **More options (`...`) > Delete** (or open the task's **Show summary > Scheduled** section and choose **Actions > Delete**), and confirm.
2. **Manage practice skills:** Open **Customize > Skills > Installed**, open `workshop-seed-data`, `exec-meeting-prep`, or `variance-action-check`, and select **More options (`...`) > Deactivate** or **Delete** for any skill you don't plan to keep.
3. **Selectively clear synthetic memory entries:** Open **Customize > Memory > Memory logs**, select your preference file under **Files**, select **Edit this memory**, remove only synthetic workshop lines, and select **Save**. **Warning:** Never select **Reset** on the **Control** tab in a real work account unless you want to erase all personal memories permanently.
4. **Clean up practice files, email drafts, Projects, and Notebooks:** Move the **Gemini Workshop Sandbox** folder to Google Drive Trash or the OneDrive or SharePoint Recycle bin (Fallback users: delete temporary exported `.docx`, `.eml`, or `.html` files from your local Downloads folder). Discard test email drafts directly in **Gmail > Drafts** (**Discard drafts**) or **Outlook > Drafts** (the Gmail connector does not provide a delete-draft action, and IT admins commonly block Outlook Delete tools). For your Lab 6 Project, remove practice files from the **Files** tab or rename the Project via **Project options > Edit** for real work, and optionally delete your practice notebook in **Gemini Notebook**.
5. **Bookmark official resources and Day 2 tracks:**
   * **Ready to scale on Day 2?** Continue to [Day 2: Scale and migrate](day2_overview.md) to add enterprise system connectors (BigQuery, Atlassian MCP, Salesforce, ServiceNow, Slack, Snowflake-managed MCP, Oracle NetSuite, Shopify, or Custom MCP) or migrate existing work from **Claude**, **Glean**, **ChatGPT Enterprise**, or **Microsoft 365 Copilot**.
   * **Gemini end-user documentation:** [Gemini for business user guide](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user)
   * **Enterprise release notes:** [Gemini for business release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes)
   * **Example business use cases:** [Example use cases in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/use-cases/example-use-cases)
   * **Getting help after Day 1:** Use in-app **Send feedback** strictly to share product suggestions with Google (it doesn't open a support ticket or carry a Service Level Agreement [SLA], and avoid attaching confidential screenshots). Whenever you hit a bug or need an investigation, workaround, or timeline, contact your organization's **Gemini Administrator** with your **Task ID** to file an official Support Case in [Gemini Admin Console](https://gemini.admin.google.com).

## Bonus self-paced sprint: model choice and visual assets (10 minutes)

Try these two optional exercises after the workshop or if your group finishes early. Unlike single-vendor tools, Gemini pairs current Gemini models with admin-enabled third-party models and built-in image, dashboard, and video creation under your company's same security rules:

* **Compare models (when third-party models are enabled by your admin):** Open the **Auto** model selector in the prompt bar to view **Auto** (smart routing), **Gemini Helium**, **Gemini Neon**, **Gemini Hydrogen**, **Gemini Carbon** (some tenants still display the **Gemini 4** prefix in the menu), and optional **Claude Opus 5.5** and **Claude Sonnet 5.5** on Google Cloud. Re-run `sample_rfp_cymbal_retail.pdf` or your Lab 2 executive briefing across two models without reconnecting tools or rewriting Skills. **Billing reminder:** Switch the model selector back to **Auto** immediately after comparing models—the selector remembers your last model across new tasks, and leaving it on Claude keeps metered third-party billing active:

![Gemini task prompt bar with the Auto model selector dropdown open showing Auto, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini 4 Carbon, Claude Opus 5.5, and Claude Sonnet 5.5](images/18_ui_model_selector.png)

* **Create visual assets:** Extend the interactive HTML KPI dashboard you built in Lab 5 into a shareable executive return-on-investment (ROI) calculator, generate an infographic summarizing your Lab 2 executive briefing with Google's built-in image generator, or draft an eight-second video concept with Google's built-in **Veo** video generator.
