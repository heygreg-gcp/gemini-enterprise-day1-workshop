# Gemini attendee quick-reference card

**Audience:** Workshop attendees and business users after Day 1  
**Purpose:** One-page desk guide to keep everyday workflows fast, accurate, and governed across Google Workspace or Microsoft 365  
**Last updated:** December 14, 2026

Use this one-page reference after Day 1 to choose the right Gemini capability, frame clear objectives, verify sensitive writes, and route support requests cleanly.

## Choose the right primitive in 10 seconds

Match your goal to the right Gemini workspace primitive before writing a prompt:

| Workspace primitive | What it stores | When to use it | Example |
| :--- | :--- | :--- | :--- |
| **Memory** | Concise personal preferences and role rules | Standing style, tone, working hours, or formatting rules you want across tasks | "Lead executive briefs with a summary table and bold shortfalls exceeding 10%." |
| **Projects** | Shared reference files and standing notes | Ongoing initiatives where multiple tasks draw on the same policy documents or plans | "Q4 Regional Variance Review" holding your priorities plan and escalation policy |
| **Skills** | Repeatable step-by-step workflows and helper scripts | Multi-step team procedures you run weekly or share across colleagues via `/skill-name` | `/exec-meeting-prep` or `/variance-action-check` |
| **Scheduled Tasks** | Cloud-hosted recurring prompts on a set cadence | Automated morning briefings or Monday status checks (confirm your time zone first) | Monday 8 AM weekly kickoff brief saved as an unsent draft |
| **Gemini Notebook** | Curated, cited multi-document synthesis | Grounded question answering across specific PDFs and plans with inline citations | Comparing three regional policy PDFs without pulling unrelated emails |

## Frame objectives with the four-part prompt formula

State the outcome instead of prompting turn by turn. Include these four elements in every high-value delegation request:

1. **Objective and audience:** State who reads the output and what format you need (for example, a three-bullet executive summary after a compact table).
2. **Approved sources:** Name the exact connected tools or files (such as Calendar, Drive, OneDrive, Outlook, or pasted notes).
3. **Verification rule:** Ask Gemini to run exact calculations on spreadsheet rows and cite the source file or email for every claim.
4. **Approval boundary:** Instruct Gemini to pause for your review before creating files, updating records, or preparing unsent drafts—and never send external emails automatically.

**Copy-paste starter template:**

```markdown
Prepare a concise leadership brief for tomorrow's [meeting name].
1. Gather context from my connected calendar, email, and [Drive or OneDrive] files for [project or account].
2. Lead with a compact summary table, bold any metric slipping by more than 10%, and list at most three recommended actions with owners.
3. Pause and show me the draft before saving a document or creating an unsent email draft.
```

## Use everyday shortcuts and safety controls

Apply these five habits during every work session:

- **Invoke saved Skills fast:** Type `/` in the task box to pick a saved Skill (or open **Customize > Skills** and select **Use now**).
- **Check sources and math:** Open **Diagnostic info** or **Files** inside a task to verify which connectors ran and confirm spreadsheet totals.
- **Steer work in progress:** Select **Canvas** to refine drafts, tables, or interactive previews without starting a new task from scratch.
- **Verify every write gate:** Review the exact recipient, file path, and payload on every approval card, then select **Not now** (or **Deny**) to revise or **Allow** (or **Allow once**) to proceed.
- **Keep time zones and schedules tidy:** Confirm **Settings > Personal > Timezone** before creating a Scheduled Task, and delete test schedules under **Scheduled** when no longer needed.

## Route product ideas and issues cleanly

Send feedback and urgent issues through the right channel so you get fast resolution:

- **Product ideas or minor quality suggestions:** Select the speech-bubble icon in the lower-left area of Gemini, choose **Send feedback**, describe the prompt and expected result, and submit.
- **Access errors, broken connectors, or outages:** Contact your company IT administrator to open a **Support Case** inside **Gemini Admin Console** (include your time stamp, workspace sign-in link, and whether you also submitted in-product feedback).
- **Official product documentation:** Review live feature guides at [Gemini Enterprise documentation](https://docs.cloud.google.com/gemini-enterprise/client).
