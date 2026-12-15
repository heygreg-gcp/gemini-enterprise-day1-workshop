# Ready-to-copy intake poll, quiz, and Day 30 pulse templates

**Audience:** Workshop facilitators and customer program leads  
**Purpose:** Copy-paste templates for Google Forms or Microsoft Forms to capture pre-workshop context, verify Day 1 and Day 2 learning, and measure Day 30 adoption  
**Last updated:** December 15, 2026

Use these four lightweight form templates to replace manual room polling and capture objective before-and-after metrics across every workshop cohort.

## Form 1: Pre-workshop attendee intake poll (one minute, send two days prior)

Configure three required fields and two optional fields so you can select the right role swaps and Day 2 modules before attendees enter the room:

1. **Primary department or function** (Multiple choice, required): Finance and planning; Sales and account management; Human resources and people operations; Legal and compliance; IT operations and engineering; Merchandising, operations, or other.
2. **Primary daily productivity suite** (Multiple choice, required): Google Workspace (Gmail, Drive, Docs, Calendar); Microsoft 365 (Outlook, OneDrive, SharePoint, Teams); Both or mixed; Restricted environment (use synthetic practice files).
3. **Which existing AI assistant workflows do you want to bring over?** (Checkboxes, required): None yet (starting fresh); Claude (Memories, Projects, Skills, or Plugins); Glean (Auto mode or Workflow agents); ChatGPT Enterprise (Custom GPTs, Plugins, or Projects); Microsoft 365 Copilot (Declarative or SharePoint agents).
4. **Which Day 2A enterprise connectors are highest priority for your team?** (Checkboxes, optional): BigQuery; Atlassian Jira and Confluence; Salesforce; ServiceNow; Slack; Custom internal APIs or MCP; None for now.
5. **Describe one recurring 30-minute task you run every week** (Short answer, optional): Example—"Compiling Monday executive status updates from email and a tracking sheet."

## Form 2: Day 1 five-question knowledge check (five minutes, end of Day 1)

Enable quiz mode (20 points per question, 100 points total) with instant answer feedback turned on. These five questions match Slide 25 and the Facilitator, quiz, and support kit verbatim (balanced answer key: `Q1=B, Q2=C, Q3=A, Q4=D, Q5=C`):

1. **Question 1—From chat to autonomous delegation:** What is the biggest difference between using a traditional AI chatbot and delegating a task to Gemini?
   - A. You must stay on the browser tab and prompt every step manually.
   - B. **You give Gemini a multi-step objective, and it plans the steps, runs connected tools and exact calculations in an isolated cloud workspace even after you close your laptop, and returns finished deliverables.** *(Correct)*
   - C. You can only search public websites without connecting internal apps.
   - D. Every workflow requires writing custom programming code before starting.
2. **Question 2—Turning repeatable work into team value:** Your team prepares the same cross-system executive status report every Monday morning. What is the fastest Day 1 way to standardize and automate it in Gemini?
   - A. Copy and paste a 10-paragraph master prompt into a new chat every Monday.
   - B. Submit an engineering ticket to build a standalone custom web application.
   - C. **Complete the workflow once in a task, save it as a reusable Skill, share the exported `.zip` with teammates, and automate weekly runs with a Scheduled Task (after confirming Settings > Personal > Timezone).** *(Correct)*
   - D. Export all company emails to a static archive each weekend.
3. **Question 3—Zero-trust security and human oversight:** How does Gemini protect sensitive credentials and prevent unapproved external actions when analyzing data or calling business apps?
   - A. **Each task runs in an isolated cloud workspace with no access to your passwords or sign-in credentials, and admin-governed write actions pause for your explicit human approval (select Not now or Deny to revise, or Allow or Allow once to proceed—never Always allow).** *(Correct)*
   - B. It stores raw employee sign-in tokens directly inside the task workspace.
   - C. It lets the AI automatically approve and send external emails on its own.
   - D. It disables all write connectors permanently across the entire organization.
4. **Question 4—Memory versus Projects:** How do you combine Memory and Projects to eliminate repeated setup across your weekly work?
   - A. Put every company document into Memory and delete your Projects each week.
   - B. Re-type your role, manager, and formatting preferences at the top of every prompt.
   - C. Memory cannot be edited or deleted once Gemini learns a preference.
   - D. **Save standing personal preferences (such as formatting rules and audience) in Memory, and group shared reference documents for a specific initiative inside a Project.** *(Correct)*
5. **Question 5—Grounded synthesis with Gemini Notebook for business:** When is **Gemini Notebook for business** the best tool to open inside Gemini on web?
   - A. When you want to run a scheduled Monday email triage job automatically.
   - B. When you want Gemini to modify live records inside Salesforce or ServiceNow.
   - C. **When you need source-grounded answers with interactive inline citations, Mind Maps, and Audio or Video Overviews anchored to a curated set of documents.** *(Correct)*
   - D. When you want to browse open web trends without any uploaded sources.

**Form 2 closing support reminder (display on quiz confirmation screen):** Use **Send feedback** strictly for product ideas (never attach confidential screenshots). Whenever you need an investigation, workaround, or timeline, share your **Task ID** (from **More actions (`...`) > Show diagnostic info > Copy info**) with your **Gemini Administrator** to open a tracked **Support Case** in **Gemini Admin Console**.

## Form 3: Day 2 four-question scale and migration check (five minutes, end of Day 2)

Enable quiz mode (25 points per question, 100 points total) for Day 2 connector and migration clinics. These four questions cover Day 2A, Day 2B, Day 2C, and Day 2D and match the Facilitator, quiz, and support kit verbatim (balanced answer key: `Q1=B, Q2=D, Q3=A, Q4=C`):

1. **Question 1—Day 2A least-privilege governance:** Which tool policy settings establish deny-by-default governance before enabling a new Day 2 connector (such as BigQuery or Custom MCP)?
   - A. Set Organization = Allow and Access for new tools = Allow, and leave Execute Sql open.
   - B. **Set Organization = Block and Access for new tools = Block first, scope approved read or Ask rules to your pilot group, and keep Execute Sql and destructive tools set to Block for read-only pilots.** *(Correct)*
   - C. Turn off Memory for all users and rely only on prompt instructions.
   - D. Register internal MCP servers with Authentication: None so users skip OAuth sign-in.
2. **Question 2—Day 2B scrubbing and Memory versus Skills:** Before moving an exported Claude Memory file, Project, Custom GPT, or Glean Workflow into Gemini, what must you do first, and where do multi-step checklists belong?
   - A. Upload raw exports immediately without opening them and paste long checklists into Memory.
   - B. Rename every export file to `.pdf` and turn on third-party models without a spend cap.
   - C. Share exports publicly to test whether browser DLP is active.
   - D. **Inspect and scrub credentials, private webhook URLs, stale trivia, and regulated records on an IT-managed device first, keep Memory lean for personal style rules, and package multi-step checklists into Skills.** *(Correct)*
3. **Question 3—Day 2C Glean triage and edit ownership:** Why should business workflow owners import or save their own converted Skills after a 90-day plus seasonal usage triage rather than having IT bulk-import every legacy agent under one central service account?
   - A. **Triage removes dormant bot sprawl first, and owner-created Skills preserve direct edit rights for the teams maintaining them (central service-account imports lock original authors into view-only access).** *(Correct)*
   - B. Central accounts cannot view Gemini Admin Console.
   - C. Gemini blocks Skills uploaded by administrators.
   - D. Skills cannot be downloaded or shared in a read-only Skills Catalog.
4. **Question 4—Day 2D ChatGPT or Copilot and Wave 2 or Wave 3 architecture:** A migrated Glean Workflow JSON, Custom GPT, or Microsoft 365 Copilot declarative agent references a proprietary internal OpenAPI webhook or shared-admin API. How should you handle it on Day 2?
   - A. Paste the shared API key directly into Gemini chat so the Skill can call it.
   - B. Disable human approval gates and use Glean's `/mcp/default` endpoint with broad write scopes.
   - C. **Keep Microsoft 365 files in place, flag the proprietary API in an Admin follow-up required table for Wave 3 OAuth 2.0 MCP wrapping instead of invoking it, and enforce read-only allowlists plus a 30- to 90-day sunset on any Wave 2 Glean MCP bridge.** *(Correct)*
   - D. Relocate every SharePoint document out of Microsoft 365 before testing.

## Form 4: Day 30 adoption pulse survey (two minutes, send 30 days after Day 1)

Send this four-question pulse to the same cohort 30 days after the workshop to quantify realized value:

1. **How many days per week do you use Gemini for work tasks?** (Multiple choice): 0 days; 1 to 2 days; 3 to 4 days; 5 days.
2. **Which Gemini features have you used at least twice in the past 30 days?** (Checkboxes): Workspace or Microsoft 365 connectors; Persistent Memory; Saved Skills (`/` commands); Scheduled Tasks; Projects; Gemini Notebook.
3. **Estimate how many hours per week Gemini saves you on recurring work:** (Multiple choice): Less than 1 hour; 1 to 2 hours; 3 to 5 hours; More than 5 hours.
4. **What single Skill, connector, or training topic would unlock the most value for your team next month?** (Short answer).
