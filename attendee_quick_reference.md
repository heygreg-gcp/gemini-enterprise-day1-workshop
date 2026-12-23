# Gemini attendee quick-reference card

**Audience:** Workshop attendees and business users after Day 1  
**Purpose:** One-page desk guide to keep everyday workflows fast, accurate, and governed across Google Workspace or Microsoft 365  
**Last updated:** December 23, 2026

Use this one-page reference after Day 1 to choose the right Gemini feature, frame clear objectives, verify sensitive actions, and route support requests cleanly.

## Choose the right Gemini feature in 10 seconds

Match your goal to the right Gemini feature before writing a prompt:

| Gemini feature | What it stores | When to use it | Everyday example |
| :--- | :--- | :--- | :--- |
| **Memory** | Concise personal preferences and role rules | Standing style, tone, working hours, or formatting rules you want across tasks | "Lead executive briefs with a summary table and bold shortfalls exceeding 10%." |
| **Projects** | Shared reference files and standing notes | Ongoing initiatives where multiple tasks draw on the same policy documents or plans | "2027 Strategic Planning" holding your priorities plan and escalation policies |
| **Skills** | Repeatable step-by-step workflows, templates, and helper files | Multi-step team procedures you run weekly or share across colleagues via `/skill-name` | `/exec-meeting-prep` or `/variance-action-check` |
| **Scheduled Tasks** | Cloud-hosted recurring prompts on a set cadence | Automated morning briefings or Monday status checks (confirm your time zone first) | Monday 8 AM Weekly Kickoff Brief |
| **Gemini Notebook** | Curated, cited multi-document synthesis | Grounded question answering across specific PDFs and plans with clickable citations (when enabled in your tenant) | Comparing three regional policy PDFs without pulling unrelated emails |

## Frame objectives with the four-part prompt formula

State the outcome instead of prompting turn by turn. Include these four elements in every high-value delegation request:

1. **Objective:** Name the finished business outcome, audience, and top takeaway (for example, a three-bullet executive summary after a compact table).
2. **Sources and connectors:** Name the exact connected apps or files (such as Calendar, Drive, OneDrive, Outlook, or pasted notes).
3. **Constraints and approval rules:** Ask Gemini to run exact calculations on spreadsheet rows, cite every source, and pause for your review before creating files or unsent email drafts—never send external emails automatically.
4. **Deliverable format:** Specify the exact finished output you need (Google Doc, Word `.docx`, Excel `.xlsx`, PDF, or interactive web dashboard).

**Copy-paste starter template:**

```markdown
Prepare a concise leadership brief for tomorrow's [meeting name].
1. Gather context from my connected calendar, email, and [Drive or OneDrive] files for [project or account].
2. Run exact calculations on any spreadsheet numbers, lead with a compact summary table, bold any metric slipping by more than 10%, and list at most three recommended actions with owners.
3. Pause and show me the draft before saving a document or creating an unsent email draft.
```

## Use everyday shortcuts and safety controls

Apply these six habits during every work session:

- **Run saved Skills fast:** Type `/` in the task box to pick a saved Skill (or open **Customize > Skills** and select **Use now**).
- **Check sources, math, and Task ID:** Select **Show summary** inside a task to verify **Context**, **Files**, and **Output**; select **More actions (`...`) > Show diagnostic info > Copy info** whenever IT needs your **Task ID**. Keep parallel research runs to three to five sub-tasks (inside the 10-active-task limit) and ask for a top warning banner if any source fails to load plus a **Conflicting or Missing Evidence** section.
- **Protect web searches and static policies:** Keep static policies, org charts, and VIP lists in versioned Drive or SharePoint files—never in **Memory** (which stores only soft style preferences). Never put internal codenames, client names, or non-public financials in prompts that trigger public Web Search.
- **Keep deliverables render-safe:** Interactive HTML dashboards in **Canvas** must be self-contained (external font and chart CDNs are blocked), and slide Skills should load `.pptx` base decks rather than `.potx`.
- **Steer work in progress:** Select **Open** on any generated deliverable card to inspect it side-by-side in **Canvas**, or send a follow-up message in the same task to revise without starting over.
- **Verify every approval prompt:** Check the exact recipient, file path, and message or file details on every approval card, then select **Not now** (or **Deny**) to revise or **Allow** (or **Allow once**) to proceed—**never select Always allow**.
- **Keep time zones and schedules tidy:** Confirm **Settings > Personal > Timezone** (or specify your city time zone in your prompt) before creating a schedule—prose alone does not register a job, so verify it under **Scheduled**. Schedule heavy morning briefs ahead of peak hours (for example, 6:30 AM) so they open in seconds; **+ New scheduled task** opens a guided chat prompt, and **Pause** and **Delete** live in the row's **More options (`...`)** menu.
- **Avoid multi-account 404 errors:** Open your company's exact `/cid/` sign-in link in a clean work browser profile (or append the matching `?authuser=N` slot if multiple Google accounts share one browser profile).
- **Save and share Skills cleanly:** Wait 25 to 30 seconds after selecting **Save skill** for the safety scan spinner to finish before navigating away. Open **Customize > Skills**, select your Skill, and choose **More options (`...`) > Download** to export a portable `.zip` archive for your team's IT-managed Skills Catalog.
- **Know where files persist:** On Google Workspace, Gemini creates an `Agents` folder in `My Drive` and saves live editable Google Docs that remain pickable across tasks; on Microsoft 365, Canvas previews Word (`.docx`) files and session deliverables live in `/workspace/deliverables/` (not reachable from a later task), so save reusable attachments to OneDrive or SharePoint first.

## Route product ideas and issues cleanly

Send feedback and urgent issues through the right channel so you get fast resolution:

- **Product ideas or minor quality suggestions:** Select the speech-bubble icon in Gemini, choose **Send feedback**, describe the prompt and expected result, and submit. **Note:** This is one-way product feedback only—not a support ticket and carries no response commitment; never attach screenshots containing confidential data.
- **Access errors, broken connectors, or outages:** Contact your company IT administrator to open a **Support Case** inside **Gemini Admin Console**. Include your **Task ID** (from **More actions (`...`) > Show diagnostic info > Copy info**), time stamp, workspace sign-in link, and whether you also submitted in-product feedback.
- **Official product documentation:** Review live feature guides at [Gemini for business user guide](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user).
