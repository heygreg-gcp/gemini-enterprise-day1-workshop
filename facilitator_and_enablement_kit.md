# Gemini Day 1 value workshop: facilitator, datasheet, quiz, and support kit

**Audience:** Workshop facilitators, cloud architects, delivery engineers, and internal workshop leads
**Last updated:** December 14, 2026

## Present the one-page executive datasheet

Use the following customer-ready copy for your executive one-pager:

### Gemini Day 1 value workshop

**Headline:** Move your teams from turn-by-turn AI chat to governed, autonomous work on Day 1.

These three outcomes summarize what your teams gain during the workshop:

* **Immediate value on your own data:** Attendees connect directly to Google Workspace or Microsoft 365 (plus optional business apps such as BigQuery, Atlassian, Salesforce, or ServiceNow) and complete real work inside your governed workspace.
* **Hands-on mastery of the agent loop (zero coding required):** Participants teach persistent Memory, delegate multi-step background tasks, save repeatable work as reusable Skills, automate Scheduled Tasks, verify exact spreadsheet calculations, and test built-in human approval checks.
* **Clear ongoing operating path:** Teams leave with three to five prioritized pilot use cases, reusable team Skills, and verified administrator governance and support paths.

Complete these prerequisites three to five business days before the session (allow one to two weeks for Microsoft 365 Entra ID app review, Conditional Access, and Workforce Identity Federation onboarding):

* Software-as-a-service (SaaS) Gemini tenant provisioned on Global data residency (use a non-production Customer ID for December pilots if regional residency or HIPAA is required, because Customer ID binding is permanent), with billing linked and seats distributed to `global (Global)`.
* Workshop attendees explicitly assigned licenses (keep Auto-assign off for bounded pilots) and provided the exact company web sign-in link.
* Base productivity connector enabled (**Google Workspace** or **Microsoft 365** with Entra ID assignment required, admin consent, and deny-by-default tool hardening) and verified via a five-minute smoke test.

Choose between these two modular agenda formats (virtual or on-site):

* **Half-day core workshop (three hours):** Welcome and web sign-in check (15 minutes); keynote and five-minute live demo (30 minutes); guided hands-on Labs 0 to 3 (60 minutes); guided hands-on Labs 4 to 6 (45 minutes); Gemini Notebook sprint (15 minutes), five-question knowledge check (five minutes), and Lab 7 cleanup plus ongoing support handoff (10 minutes). *(Tip: insert a five- to 10-minute break at the 1:45 mark by shortening Lab 0 for pre-connected Workspace tenants or trimming Notebook to 10 minutes; do not shorten Lab 0 for Microsoft 365 cohorts.)*
* **Optional Day 2 tracks (Scale and migrate, 45 to 180 minutes):** Mix and match [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) (BigQuery, Atlassian MCP, Salesforce, ServiceNow, Slack, or Custom MCP), [Day 2B: Migrate from Claude](day2_migrate_claude.md) (Memories, Projects, Custom Skills, Artifacts, Scheduled Tasks, and opt-in Claude 5.5 model choice), and [Day 2C: Migrate from Glean](day2_migrate_glean.md) (80/20 triage, Auto Mode `spec.yaml` and Workflow Mode `.json` conversion to editable Gemini Skills, Collections to Projects and Notebook, and optional read-only Glean MCP coexistence).
* **Optional afternoon build sprint (three additional hours):** Role-based use-case ideation and ranking (30 minutes); small-team prototyping across two 60-minute stages to build one Skill, one Project, and one Scheduled Task per team (120 minutes); live team showcases and 30-day scorecard review (30 minutes).


## Run the facilitator pre-flight checklist

Complete these checks 24 hours and 30 minutes before going live so room logistics never stall the session:

1. **T-24 hours:** Confirm the IT administrator completed the Day-0 smoke test as a non-admin attendee (including Gemini Notebook), shared the exact `/cid/` or Workforce Identity Federation (WIF) link, and verified that `starter_pack/` files download past corporate browser data loss prevention (DLP) rules (or pre-staged them in a shared Drive or SharePoint folder plus plain-text fallbacks).
2. **T-24 hours:** Confirm whether optional third-party models (Claude) or add-on connectors are enabled, and pre-stage your five-minute live demo in a clean Chrome or Edge for Business work profile signed in only to your demo account.
3. **T-30 minutes:** Post the company sign-in link and `starter_pack/` download link in the meeting chat, open the slide deck in Presenter View (noting that Slide 16 is for pre-work admin calls and can be skimmed in 30 seconds live), and keep backup `.zip` files ready (`exec-meeting-prep.zip` and `variance-action-check.zip`).


## Deliver the 30-minute keynote and five-minute live demo

Structure the opening 30 minutes around five tight beats so executives, IT leaders, and everyday workers align immediately:

1. **The shift (three minutes, Slides 3 to 5):** Contrast turn-by-turn search and chat against autonomous delegation (**"A chatbot gives you an answer. An agent gives you a result."**). Emphasize "one agent, not a thousand"—one prompt box across web and mobile (with desktop, Slack, and Microsoft Teams targeting Q1 2027, subject to change) backed by one persistent memory.
2. **Six differentiators and two proof points (seven minutes, Slides 6 to 9):** Walk through the six December 9 general availability (GA) pillars (one universal agent, same agent everywhere, knows your business, inherits core enterprise controls, model choice across Gemini 4 and opt-in Claude on Google Cloud with OpenAI targeting Q1 2027, and team extensibility via Skills and Preview Minis). Highlight two verified workflow patterns from the December 9 launch blog relevant to the room (such as cross-system proposal synthesis combining mail, docs, and spreadsheets, or live BigQuery warehouse analysis blended with unstructured policy documents).
3. **Live five-minute demo (five minutes, pause after Slide 9):** Demonstrate the agent loop live before attendees touch keyboards. Start a fresh task on your sandbox tenant with this single prompt: `Cross-reference my upcoming priority meeting with recent policy documents and email threads, summarize three risks and decisions needed in a table first, and pause before creating an unsent email draft to my manager.` While Gemini runs, switch tabs to **Customize > Connectors** for five seconds and return to show uninterrupted background execution, then point out the finished document in **Canvas** and the approval pause. *(Fallback if live network stalls: show Slide 20's live permission card and `images/31_ui_variance_kpi_dashboard.png`.)*
4. **Enterprise trust for the Chief Information Officer (CIO), Chief Information Security Officer (CISO), and Chief Financial Officer (CFO) (10 minutes, Slides 10 to 12):**
   * **Four CIO and CISO questions:** Who is the agent? (Unique cryptographic Secure Production Identity Framework for Everyone [SPIFFE] workload identity.) What can it do? (Admin-approved connector and skill allowlists plus Gateway-enforced **`Ask`** approval prompts—note that **`Allow if safe`** runs low-risk calls automatically and users can select sticky **`Always allow`**, so irreversible or privileged tools must be set to **`Block`**.) What did it do? (Caller, agent, and owner attribution for governed tool calls in Cloud Audit Logs.) What stays outside the sandbox? (Ephemeral, zero-credential gVisor-sandboxed execution environment behind policy-enforced Agent Gateway and Model Armor.)
   * **CFO predictability:** Unified pooled monthly dollar quota on Enterprise Standard and Enterprise Plus plans (shared with eligible Gemini developer seats under your Enterprise plan), per-user pooled quota multipliers and project monthly spend limits live in Cloud Console, real-time usage visibility in Gemini Admin Console, and Google Cloud Flexible Savings Plan (FSP) commitment discounts on eligible usage. Commercial pricing and commitment schedules are provided separately in your organization's Google Cloud order form or proposal.
5. **Honest GA boundaries (five minutes, Slide 13):** State clearly what runs as of December 9, 2026 versus Q1 2027 roadmap targets (informational only and subject to change) so there are zero surprises during labs:
   * **Live as of December 9, 2026:** Gemini on web and mobile, background multi-step Tasks, live steering, parallel helper tasks, Scheduled Tasks, personal Projects, four-layer Memory, Skills, Plugins, over 65 GA and Preview connectors (with BigQuery and Custom Model Context Protocol [MCP] in Preview), Gemini Notebook for business, Gemini 4 plus opt-in Claude on Google Cloud, Gemini Admin Console, and Global data residency.
   * **Preview or Q1 2027 target roadmap (subject to change):** Personal and Team Minis (personal Preview off by default; Team Minis fast-follow), desktop app, built-in Slack and Microsoft Teams surfaces, OpenAI models in Gemini agent, shared team Projects, United States and European Union data residency, ISO certifications, SOC and PCI DSS compliance attestations, HIPAA eligibility (requiring an executed Business Associate Agreement [BAA]), Customer-Managed Encryption Keys (CMEK), hard per-user pay-as-you-go spend caps, and multi-instance development and production support.


## Send workshop readiness and follow-up emails

Use these three copy-pasteable templates to coordinate administrators before the session, prepare attendees without technical jargon, and drive ongoing adoption.

### Template 1: Admin pre-work kickoff (five business days before workshop)

**Subject:** `[Action required] Admin setup for your Gemini Day 1 value workshop`

```markdown
Hi {Admin preferred name},

We're looking forward to running your Gemini Day 1 value workshop on {Workshop date} at {Start time and time zone}. Completing the environment checklist by {Deadline date} at {Deadline time and time zone} helps every attendee sign in cleanly and work against approved pilot data from minute one.

Please complete these eight items using the Admin setup and prerequisites guide:
1. Verify your Cloud Identity Gemini Admin group carries the Security label in Google Admin Console with zero nested non-security groups.
2. Confirm your Cloud Billing account is linked to your Global Google-Hosted Project (GHP), distribute seats to global (Global) under Plans and billing > Distribute Licenses, and assign workshop seats (keep Auto-assign off for bounded pilots).
3. If enabling optional Claude models, set a Project monthly spend limit and single-user quota multiplier in Cloud Console Usage & Spending before turning on Pay-as-you-go overages.
4. Enable your base productivity connector (Google Workspace or Microsoft 365) in Gemini Admin Console under Library > Connectors. For pure Microsoft 365 tenants, disable Google Workspace connectors, instantiate the "Gemini Enterprise" Entra app (83280004-773d-476e-ae7c-ba67206b5af1), set Assignment required = Yes for your pilot group before granting admin consent, lock down Organization default tools to Block before scoping your Workshop User Group, review Conditional Access (device, IP, CAE, Token Protection, Sign-in Frequency) and Purview RMS encryption, and have fresh test accounts open OneDrive once.
5. Keep Ask approval policies active on Gmail or Outlook Create Draft so attendees test real safety checks during Lab 5.
6. Confirm starter_pack files download cleanly past browser DLP policies (or stage them in a shared Drive or SharePoint folder plus plain-text copies for Projects and Notebook).
7. Verify Gemini Notebook opens cleanly for a non-admin attendee.
8. Run the five-minute Day-0 smoke test as a non-admin attendee and reply with your verified company sign-in link (/cid/ or Workforce Identity Federation URL).

Reply here if you hit any setup error so our engineering team can resolve it before the session.

Thanks,
{Facilitator name}
```

### Template 2: Attendee invite and prep note (one business day before workshop)

**Subject:** `[Action required] Prepare for tomorrow's Gemini Day 1 value workshop (no coding required)`

```markdown
Hi team,

Tomorrow's Gemini Day 1 value workshop moves you from basic AI chat to delegating real multi-step work across your everyday emails, calendar, spreadsheets, and documents. No programming or technical background is required.

Before we start at {Start time and time zone} on {Workshop date}, complete these three quick steps:
1. Open our company's Gemini sign-in link in a Chrome or Edge for Business window signed in only to your work account (not a mixed personal profile): {Insert your company sign-in link}
2. Confirm you can sign in to Gemini on web (we'll connect your workspace tools together during Lab 0, and a Zero-Connector Fallback path is ready if your connectors are still awaiting approval).
3. Download the workshop practice files (required if your workspace connectors aren't active yet, and used in Lab 5 and Gemini Notebook)—do not unzip .zip files; keep them compressed as .zip archives: {Insert your workshop practice files link}

Bring one recurring non-sensitive weekly report, meeting prep routine, or spreadsheet check you want to automate.

Thanks,
{Facilitator name}
```

### Template 3: Post-workshop follow-up and support handoff (Day 2)

**Subject:** `Resources and next steps from your Gemini Day 1 value workshop`

```markdown
Hi team,

Thanks for joining yesterday's Gemini Day 1 value workshop. You built reusable Skills, tested exact verified calculations with approval checks, automated a recurring Scheduled Task, and ran parallel project briefs.

Keep momentum going this week with three next steps:
1. Share a Skill with a teammate: open Customize > Skills, select More options (...) > Download, and share the .zip archive via a Drive, OneDrive, or SharePoint link so teammates can import it via + Add skill > Upload.
2. Put one recurring workflow into production: refine the Skill or Scheduled Task you built and track weekly time saved against your pilot scorecard (note that unattended Scheduled Tasks pause automatically after 14 days without an interactive Gemini session and resume the next time you sign in).
3. Use the right support path: select Send feedback inside Gemini strictly for product suggestions (do not attach confidential screenshots). For any bug, broken connector, or account issue that needs an investigation or timeline, contact your Gemini Administrator with your Task ID (found under More actions (...) > Show diagnostic info) so they can open a tracked Support Case in Gemini Admin Console.

Bookmark these official guides for self-paced learning:
- [Gemini user guides (web and mobile)](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user)
- [Gemini for business release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes)
- [Example business use cases](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/use-cases/example-use-cases)

Thanks,
{Facilitator name}
```


## Recover quickly from live workshop snags

Keep this recovery cheat sheet open during delivery so a single workspace hiccup never stalls the room:

| Live issue during workshop | Immediate 30-second facilitator recovery | Follow-up root-cause fix |
| :--- | :--- | :--- |
| Attendee hits `AADSTS90094` ("Need admin approval") or `AADSTS50105` | Move that attendee onto the **Fallback (No Connectors Yet)** track using `q4_operational_priorities_plan.pdf`, `customer_escalation_sla_policy.pdf`, `sample_rfp_cymbal_retail.pdf`, and `variance_sample.xlsx` so they finish every lab on pace | Entra ID admin sets **Assignment required? = Yes**, assigns the workshop group, and grants admin consent on **Gemini Enterprise** (`83280004-773d-476e-ae7c-ba67206b5af1`) |
| Attendee hits `AADSTS53003`, `AADSTS53000`, `AADSTS50173`, or `AADSTS70043` | Move that attendee onto the **Fallback (No Connectors Yet)** track so they stay on pace with the room | Review Interactive and Non-interactive Entra sign-in logs for Conditional Access, CAE Strict Location, Token Protection, Sign-in Frequency, or SharePoint Unmanaged Device blocks |
| Attendee sees `"Couldn't load workspace configuration"` or `"Couldn't load projects"` | Pair the attendee with a neighbor for Lab 0 while the Cloud Billing admin fixes seat distribution | In Google Cloud Console, open **Gemini Enterprise > Plans and billing > Distribute Licenses**, add a **global (Global)** seat distribution to the GHP ID, select **Submit**, and refresh |
| Attendee sees `"Issue setting up your Google Sandbox"` | Have the attendee open a fresh Chrome or Edge for Business profile signed in solely to their work account (zero personal Gmail accounts in that window) | Align internal IT guidance on dedicated work browser profiles |
| Brand-new Microsoft 365 test user hits OneDrive `mysite not found` | Have the attendee open OneDrive in a separate browser tab once (takes 30 seconds to provision) or attach files locally | Run `Request-SPOPersonalSite` in SharePoint PowerShell when staging future Microsoft 365 test cohorts |
| Third-party models (Claude) do not appear in the model selector | Keep the room on **Auto** (Gemini 4 smart routing) and skip only the two-model comparison bullet in the Bonus sprint | Admin sets a project spend limit, enables Pay-as-you-go overages, toggles Claude on in Gemini Admin Console **Configurations**, and waits 15 minutes |
| Labs 2 or 3 run 10 minutes behind schedule | Have attendees upload `exec-meeting-prep.zip` (or `variance-action-check.zip` for Lab 5) from `starter_pack/backup_skills/` under **Customize > Skills > + Add skill > Upload** (15 seconds) so the whole room stays together for Labs 4 to 6 | Attendees customize their uploaded Skill manually after the session |
| BigQuery returns `403 Permission Denied` during Day 2A (Add-On 1) | Share screen on facilitator's sandbox tenant to finish the query demo | Verify the three project-level IAM roles plus dataset-scoped `bigquery.dataViewer` (via Console or `bq update --source` with Entra Group Object ID GUID for WIF), confirm `bigquery.googleapis.com` is enabled on the customer billing project, and check VPC-SC ingress rules |
| Claude or Glean Skill upload fails safety scan or hits browser DLP during Day 2B or Day 2C | Have attendees open **Customize > Skills > + Add skill > Create manually** and paste the converted `SKILL.md` text directly | Verify top-level `SKILL.md` uses valid lowercase kebab-case `name` (64 characters or fewer), scrub any hardcoded API keys or tokens, and align browser DLP upload rules with IT |
| Glean migration workflow depends on event webhooks or service-account bulk import | Keep Wave 1 focused on user-imported Chat, Input Form, and Schedule agents so authors retain edit rights, and log webhook triggers for Wave 3 engineering review | Never bulk-import user agents under a central service account (locks authors to view-only); use Glean's read-only MCP Server for phased coexistence and route event-driven triggers to Cloud Run, ADK, or Workspace Studio |
| Corporate browser policy blocks local file uploads | Connected users: reference shared Drive or SharePoint copies of `starter_pack/` by file name (Labs 0–5); Fallback, Projects, and Notebook users: paste plain-text copies into the prompt, **Add text**, **Copied text**, or **Create manually** | Align corporate browser DLP upload policies with IT before expanding to additional cohorts |
| Lab 7 cleanup cannot delete Gmail or Outlook drafts via prompt | Tell attendees to discard test drafts directly inside **Gmail > Drafts > Discard drafts** or **Outlook > Drafts** | Expected behavior (Gmail connector omits delete-draft, and IT admins commonly block Outlook Delete tools) |


## Run the five-question Day 1 workshop quiz

Keep the screen paused on Slide 24 (or press `B` to blank the screen) while reading these five questions aloud, then advance to Slide 25 to recap the answers (note for the Gemini Notebook RFP gap exercise: remind attendees that Q1 2027 targets such as EU residency, SOC/ISO, and CMEK must be flagged as **roadmap gaps, subject to change**, rather than confirmed December GA capabilities):

1. **Question 1—From chat to autonomous delegation:** What is the biggest difference between using a traditional AI chatbot and delegating a task to Gemini?
   * A) You must stay on the browser tab and prompt every step manually.
   * **B)** *(Correct)* You give Gemini a multi-step objective, and it plans the steps, runs connected tools and exact calculations in an isolated cloud workspace even after you close your laptop, and returns finished deliverables.
   * C) You can only search public websites without connecting internal apps.
   * D) Every workflow requires writing custom programming code before starting.
2. **Question 2—Turning repeatable work into team value:** Your team prepares the same cross-system executive status report every Monday morning. What is the fastest Day 1 way to standardize and automate it in Gemini?
   * A) Copy and paste a 10-paragraph master prompt into a new chat every Monday.
   * B) Submit an engineering ticket to build a standalone custom web application.
   * **C)** *(Correct)* Complete the workflow once in a task, save it as a reusable Skill, share the exported `.zip` with teammates, and automate weekly runs with a Scheduled Task.
   * D) Export all company emails to a static archive each weekend.
3. **Question 3—Zero-trust security and human oversight:** How does Gemini protect sensitive credentials and prevent unapproved external actions when analyzing data or calling business apps?
   * A) It stores raw employee sign-in tokens directly inside the task workspace.
   * B) It lets the AI automatically approve and send external emails on its own.
   * **C)** *(Correct)* Each task runs in an isolated cloud workspace that has no access to your passwords or sign-in tokens, and admin-governed write actions pause for your explicit human approval before creating drafts or modifying files.
   * D) It disables all write connectors permanently across the entire organization.
4. **Question 4—Memory versus Projects:** How do you combine Memory and Projects to eliminate repeated setup across your weekly work?
   * A) Put every company document into Memory and delete your Projects each week.
   * **B)** *(Correct)* Save standing personal preferences (such as formatting rules and audience) in Memory, and group shared reference documents for a specific initiative inside a Project.
   * C) Re-type your role, manager, and formatting preferences at the top of every prompt.
   * D) Memory cannot be edited or deleted once Gemini learns a preference.
5. **Question 5—Grounded synthesis with Gemini Notebook for business:** When is **Gemini Notebook for business** the best tool to open inside Gemini on web?
   * A) When you want to run a scheduled Monday email triage job automatically.
   * B) When you want Gemini to modify live records inside Salesforce or ServiceNow.
   * **C)** *(Correct)* When you need source-grounded answers with interactive inline citations, Mind Maps, and Audio or Video Overviews anchored to a curated set of documents.
   * D) When you want to browse open web trends without any uploaded sources.


## Capture afternoon use cases and score Day 1 outcomes

During the optional afternoon build sprint (or at the close of a half-day session), guide teams to select **three to five pilot use cases** using this scorecard template. For Zero-Connector Fallback teams, build the Skill on uploaded non-sensitive exports in Stage 2, schedule a weekly Web Search intelligence brief with a conversational approval pause in Stage 3, and log connector approval as a Week 1 IT follow-up (`Partial` status):

| Use case name and business owner | Target systems (Base and Add-on) | Day 1 pattern (Task, Skill, Schedule, Project, or Notebook) | Approval check required | Baseline time versus target outcome | Pilot status (Working, Partial, Blocked) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *Example: Monday Executive Business Review* | *Workspace or Microsoft 365 and BigQuery* | *Reusable Skill and Monday 8 AM Scheduled Task* | *Allow once before drafting stakeholder email* | *Illustrative example (not a guaranteed outcome): four hours manual reduced to a 15-minute review* | *Working* |
| *Customer use case 1* | | | | | |
| *Customer use case 2* | | | | | |
| *Customer use case 3* | | | | | |

After the workshop, track weekly adoption, task completion rate, response time, and retention directly in Gemini Admin Console under **Analytics**:

![Gemini Admin Console Analytics Adoption dashboard displaying Daily active users, Task completion rate, Response time, Latency, and 7-day and 28-day Retention metrics](images/26_gac_analytics_adoption.png)


## Enable ongoing customer support and self-paced learning

Review these exact support workflows during the final 10 minutes so customers never confuse in-product feedback with a tracked support ticket.

### Support escalation path (customer-facing)

Use the following escalation matrix to route product suggestions and technical support cases cleanly:

| Who needs help | What happened | Exact action to take |
| :--- | :--- | :--- |
| **End user** | Wants to suggest a feature improvement or share general quality feedback | Select **Send feedback** inside Gemini (do not attach screenshots containing confidential or regulated data). **Important:** This sends a one-way report with no support ticket, no Service Level Agreement (SLA), and no closed-loop follow-up. |
| **End user** | Encounters a bug, broken connector, login error, or needs an investigation, workaround, or timeline | Contact your organization's **Gemini Administrator** to open a Support Case (include the **Task ID** from `... > Show diagnostic info` and note if in-product feedback was also submitted). |
| **Gemini Administrator (Enterprise Standard, Enterprise Plus, or Pay-as-you-go)** | Needs technical investigation, workaround, or escalation for Gemini | Sign in to [Gemini Admin Console](https://gemini.admin.google.com) and select **Contact support** in the main navigation menu. This opens **Google Cloud Tech Concierge** and routes the case to the Google Cloud AI and machine learning (ML) technical support team. |
| **Workspace or Microsoft 365 Identity Administrator** | Needs support for core Google Workspace services (Gmail, Drive) or Microsoft Entra ID, Conditional Access, Exchange, SharePoint, or OneDrive | For Google Workspace, open [Google Admin Console](https://admin.google.com) and select **Support** (Google Workspace Concierge). For Microsoft 365 or Entra ID (`AADSTS*`, Conditional Access, OneDrive), use Microsoft Entra admin center, Microsoft 365 admin center, and Microsoft Support. |

The following Gemini Admin Console screenshots show how an administrator opens **Contact support** and connects directly to a technical support representative with a tracked case number:

![Gemini Admin Console Home screen showing the settings menu open with the Contact support option selected](images/20_gac_home_contact_support.png)

![Gemini Admin Console Contact support chat window showing Talk to a rep handoff and a newly generated Support Case number](images/21_gac_support_case_chat.png)

By contrast, the following in-app **Send feedback** dialog submits one-way product feedback and diagnostics to Google without opening a tracked support ticket or SLA:

![Gemini in-product Send feedback modal showing Report an issue and Suggest an idea tabs with an optional screenshot checkbox](images/22_ui_send_feedback_modal.png)

### Official customer self-paced learning resources

Share these curated public links in your post-workshop follow-up email:

* **Gemini for business overview:** [Enterprise, Enterprise Plus, and Pay-as-you-go documentation](https://docs.cloud.google.com/gemini-enterprise/client/enterprise)
* **Complete user guide (web and mobile):** [Gemini user guides](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user)
* **Core feature deep dives:** [Run tasks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/run-tasks), [Schedule tasks](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/scheduled-tasks), [Create and use skills](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/use-skills), [Personalize memory](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/personalize-memory), [Create projects](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/web/create-projects), [Connectors catalog](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/connectors), and [Gemini Notebook for business](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/notebook)
* **Security and release updates:** [Security and governance](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/security) and [Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes)
* **Launch announcement:** [Scaling the Gemini agent for every business (Google Cloud Blog, December 9, 2026)](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)
