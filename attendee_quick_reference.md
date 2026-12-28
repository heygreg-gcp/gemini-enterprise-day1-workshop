# Gemini attendee quick-reference card

**One-page desk guide for Google Workspace, Microsoft 365, and zero-connector mode** · Updated December 28, 2026

## Pick the right feature in 10 seconds

Choose the Gemini feature that matches your goal before writing a prompt:

| Feature | What it stores | Best use | Example |
| :--- | :--- | :--- | :--- |
| **Memory** | Soft personal style rules | Formatting and tone across tasks | Table first; bold drops over 10% |
| **Projects** | Shared files (`+ Add text` on Fallback) | Ongoing work with shared docs | `2027 Strategic Planning` |
| **Skills** | Repeatable steps (`+ Create manually` on Fallback) | Weekly routines run via `/` | `/exec-meeting-prep` |
| **Scheduled Tasks** | Cloud recurring prompts | Morning or Monday briefs (`Weekly Market Brief` on Fallback) | Monday 8 AM kickoff brief |
| **Gemini Notebook** | Cited source set (`+ Copied text` on Fallback) | Q&A over specific PDFs (when enabled) | Compare three policy PDFs |

## Four-part starter prompt

Copy and edit this outcome-focused template instead of prompting turn by turn:

```text
Prepare a brief for [meeting or topic].
Sources: [Calendar, mail, Drive/OneDrive — or attached/pasted notes].
Rules: Run exact math, cite sources, bold drops over 10%, and pause before any draft (never send email).
Output: [Google Doc, Word .docx, Excel .xlsx, PDF, or self-contained HTML] with a table first and three bullets max.
```

## Six everyday habits

Apply these six habits during every session:

1. **Run and share Skills cleanly:** Type `/` (or **Use now**); wait 25 to 30 seconds after **Save skill**. Share `.zip` links via Drive, OneDrive, or SharePoint—never email—or plain text for **Create manually**.
2. **Verify every approval card:** Check recipient and content; select **Allow once** (Google), **Allow** (Microsoft 365), or **Deny / Not now** *(chat-only pause on Fallback)*—**never select Always allow**.
3. **Audit sources and Task ID:** Open **Show summary** to inspect sources and outputs. Copy your **Task ID** via **More actions (`...`) > Show diagnostic info > Copy info** for IT support.
4. **Check schedules and time zones:** Set **Settings > Personal > Timezone** first and confirm the job appears under **Scheduled** (prose alone does not schedule a job).
5. **Protect company data:** Store static policies, org charts, and VIP lists in Drive, SharePoint, or Projects—never **Memory**. Keep internal names and financials out of Web Search and **Send feedback** screenshots.
6. **Know where files persist:** Use a work profile (`?authuser=N` if HTTP 404). Track A Google Docs stay in `My Drive` (`Agents`); Track B and Fallback outputs live in a temporary session folder (`/workspace/deliverables/`)—download or save them to keep.

## Get help cleanly

Route product ideas, technical bugs, and self-paced learning to the right place:

| Need | Where to go | Important note |
| :--- | :--- | :--- |
| Product idea or suggestion | Speech-bubble icon > **Send feedback** | One-way only (no ticket or service level agreement [SLA]); no confidential screenshots |
| Bug, broken connector, or outage | Ask your IT admin for a **Support Case** in Gemini Admin Console | Include your **Task ID**, timestamp, and workspace link |
| Official docs | [Gemini for business user guide](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user) | Admins manage active Skills under **Library > Skills** |
