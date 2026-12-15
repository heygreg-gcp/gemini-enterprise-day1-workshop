# Gemini Day 1 value workshop: facilitator, datasheet, quiz, and support kit

**Audience:** Workshop facilitators, cloud architects, delivery engineers, and internal workshop leads
**Second-monitor cue card:** Keep the one-page [Facilitator pocket runbook (PDF)](starter_pack/facilitator_pocket_runbook.pdf) open alongside Presenter View for minute-by-minute timing, the live demo prompt, and 30-second snag recoveries
**Last updated:** December 15, 2026

## Present the one-page executive datasheet

Use the following customer-ready copy for your executive one-pager:

### Gemini Day 1 value workshop

**Headline:** Move your teams from turn-by-turn AI chat to governed, autonomous work on Day 1.

These three outcomes summarize what your teams gain during the workshop:

* **Immediate value on your own data:** Attendees connect directly to Google Workspace or Microsoft 365 (plus optional business apps such as BigQuery, Atlassian, Salesforce, or ServiceNow) and complete real work inside your governed workspace.
* **Hands-on mastery of the agent loop (zero coding required):** Participants teach persistent Memory, delegate multi-step background tasks, save repeatable work as reusable Skills, automate Scheduled Tasks, verify exact spreadsheet calculations, and test built-in human approval checks.
* **Clear ongoing operating path:** Teams leave Day 1 with reusable team Skills, automated Scheduled Tasks, and verified administrator governance and support paths—plus three to five prioritized pilot use cases captured during the optional afternoon build sprint (or async post-workshop follow-up).

Complete these prerequisites three to five business days before the session (allow 10 business days for Microsoft 365 Entra ID app review, Conditional Access, Workforce Identity Federation onboarding, and Day 2 enterprise connectors):

* Software-as-a-service (SaaS) Gemini tenant provisioned on Global data residency (use a non-production Customer ID for December pilots if regional residency, CMEK, SOC 2, ISO 27001, PCI DSS, or HIPAA is required, because Customer ID binding is permanent), with billing linked and seats distributed to `global (Global)`.
* Workshop attendees explicitly assigned licenses (keep Auto-assign off for bounded pilots) and provided the exact company web sign-in link.
* Base productivity connector enabled (**Google Workspace** or **Microsoft 365** with Entra ID Service Principal provisioned via PowerShell, assignment required, admin consent, and deny-by-default tool hardening) and verified via positive and negative smoke tests.

Choose from these three modular agenda formats (virtual or on-site):

* **Half-day core workshop (three hours):** Welcome and web sign-in check (15 minutes); keynote and five-minute live demo (25 minutes); guided hands-on Labs 0 to 3 (60 minutes); **bio and catch-up break (10 minutes)**; guided hands-on Labs 4 to 6 (45 minutes); Gemini Notebook sprint (10 minutes), five-question knowledge check (five minutes), and Lab 7 cleanup plus ongoing support handoff (10 minutes).
* **Optional afternoon build sprint (three additional hours, 180 minutes exact):** Stage 1 role-based use-case ideation and ranking (30 minutes); Stage 2 build one working Skill on team data (55 minutes); **break (10 minutes)**; Stage 3 automate with a Project, Scheduled Task, and approval gate (55 minutes); Stage 4 live team showcases and 30-day scorecard review (30 minutes).
* **Optional Day 2 tracks (Scale and migrate, 30 to 180 minutes):** Mix and match [Day 2A: Enterprise connectors](day2_enterprise_connectors.md) (**BigQuery [Public Preview]**, **Atlassian Model Context Protocol [MCP] v2**, **Salesforce**, **ServiceNow**, **Slack [GA]**, or **Custom MCP [Preview]**—15 to 20 minutes hands-on per pre-configured connector, or 35 to 40 minutes end to end with admin verification), [Day 2B: Migrate from Claude](day2_migrate_claude.md) (Memories via **Import with Gemini**, Projects, custom skills, Plugin unbundling, Artifacts, Scheduled Tasks, and opt-in Claude 5.5 models on separate pay-as-you-go billing), [Day 2C: Migrate from Glean](day2_migrate_glean.md) (90-day triage, Auto mode and Workflow mode conversion to owner-editable Skills, Collections to Projects and Notebook, and optional read-only Glean MCP coexistence), and [Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot](day2_migrate_chatgpt_copilot.md) (ChatGPT Memory and Custom GPTs or Plugins plus Microsoft 365 Copilot `declarativeAgent.json` conversion).


## Run the facilitator pre-flight checklist

Complete these checks from T-5 business days (T-10 business days for Microsoft 365 Entra ID or Day 2 connectors) through T-30 minutes so room logistics never stall the session:

1. **T-5 to T-10 business days (admin kickoff and standby staffing):** Send **Template 1** below with the printable `starter_pack/admin_readiness_checklist.pdf` and link to `setup_gemini.md`. Confirm a named standby IT, Entra ID, and Cloud Billing administrator is reachable during the live session, and assign one teaching assistant (TA) for cohorts larger than 15 attendees.
2. **T-48 hours (attendee intake poll and Day 1 readiness):** Build live Google Form or Microsoft Form links from `starter_pack/intake_and_quiz_template.md` (Forms 1 to 4) and send **Form 1** so you can pre-stage matching role swaps from `starter_pack/role_prompt_pack.md`. Confirm the IT administrator completed positive and negative Day-0 smoke tests as a non-admin attendee (including Gemini Notebook), shared the exact `/cid/` or Workforce Identity Federation (WIF) link, and verified that `starter_pack/` files (including `attendee_quick_reference.pdf`) download cleanly under corporate browser data loss prevention (DLP) rules (or pre-staged them in an IT-sanctioned Drive or SharePoint folder plus plain-text fallbacks).
3. **T-48 to T-24 hours (Day 2 discovery and export smoke test, when delivering Day 2 tracks):** Confirm which legacy platform is in scope (Claude, Glean, ChatGPT Enterprise, Microsoft 365 Copilot, or enterprise connectors), verify non-production sandboxes for Day 2A connectors and any Wave 2 Glean MCP OAuth bridge (never wire a Glean MCP bridge cold in front of a room), ask one volunteer builder or administrator to export one live Claude Project, Glean agent, Custom GPT, or Copilot declarative agent 48 hours ahead of time to confirm vendor export rights and browser upload behavior (falling back to `starter_pack/migration_samples/` if vendor permissions are pending), confirm whether Glean admins pre-exported a **90-day agent usage report** (`Glean Admin Console > Insights > Agents`), confirm where the customer will host its read-only team **Skills Catalog** (Drive, SharePoint, or Git), and confirm whether third-party Claude 5.5 models (plus pay-as-you-go spend caps) are approved by InfoSec and Procurement.
4. **T-24 hours (live demo reset, attendee invite, and empty-account check):** Send **Template 2** (attendee invite and prep note) with the verified sign-in link and `starter_pack/` link. Reset and re-seed your sandbox demo account (run `workshop-seed-data.zip` if empty, and confirm `Create Draft` is set to **`Ask`** so your approval card fires cleanly). Pre-open `images/31_ui_variance_kpi_dashboard.png` as your offline demo fallback, confirm whether attendee test accounts are empty (pre-seed with `workshop-seed-data.zip` ahead of time if needed), and check room audio-visual (AV) projection, 125% browser zoom, and Do Not Disturb mode on your presenter laptop.
5. **T-30 minutes (room staging and slide cues):** Post the company sign-in link, `starter_pack/` download link, live Form 2 quiz link, and `starter_pack/attendee_quick_reference.pdf` in the meeting chat. Open the slide deck in Presenter View with these exact cues: skim **Slide 16** in 30 seconds (admin pre-work overview), **skip Slides 21 to 23 (Day 2A)** during a core Day 1 session, pause on **Slide 24** (or press `B` to blank the screen) while running the five-question quiz before revealing answers on **Slide 25**, close on **Slides 26 to 28**, and reserve **Slides 29 to 31** for optional Day 2B, Day 2C, and Day 2D clinics. Keep backup `.zip` files ready (`exec-meeting-prep.zip` and `variance-action-check.zip`) plus Lab 5's exact verification numbers (`-$141,000.00` total across three rows; `-$68,000.00` and `-17.89%` for Central Enterprise after excluding MidMarket; `Not now` or `Deny`, then `Allow` or `Allow once`).


## Deliver the 25-minute keynote (including the five-minute live demo)

Structure the opening 25 minutes around five tight beats so executives, IT leaders, and everyday workers align immediately:

1. **The shift (three minutes, Slides 3 to 5):** Contrast turn-by-turn search and chat against autonomous delegation (**"A chatbot gives you an answer. An agent gives you a result."**). Emphasize "one agent, not a thousand"—one prompt box across web and mobile (with desktop, Slack, and Microsoft Teams targeting Q1 2027, subject to change) backed by one persistent memory.
2. **Six differentiators and two proof points (five minutes, Slides 6 to 9):** Walk through the six December 9 general availability (GA) pillars (one universal agent, same agent everywhere, knows your business, inherits core enterprise controls, model choice across Gemini 4 and opt-in Claude on Google Cloud with OpenAI targeting Q1 2027, and team extensibility via Skills and Preview specialized agents). Highlight two verified workflow patterns from the December 9 launch blog relevant to the room (such as cross-system proposal synthesis combining mail, docs, and spreadsheets, or live BigQuery warehouse analysis blended with unstructured policy documents).
3. **Live five-minute demo (five minutes, pause after Slide 9):** Demonstrate the agent loop live before attendees touch keyboards. Start a fresh task on your sandbox tenant with this single prompt: `Cross-reference my upcoming priority meeting with recent policy documents and email threads, summarize three risks and decisions needed in a table first, and pause before creating an unsent email draft to my manager.` While Gemini runs, switch tabs to **Customize > Connectors** for five seconds and return to show uninterrupted background execution, then point out the finished document in **Canvas** and the approval pause. *(Fallback if live network stalls: show Slide 20's live permission card and `images/31_ui_variance_kpi_dashboard.png`.)*
4. **Enterprise trust for the Chief Information Officer (CIO), Chief Information Security Officer (CISO), and Chief Financial Officer (CFO) (seven minutes, Slides 10 to 12):**
   * **Four CIO and CISO questions:** Who is the agent? (Unique cryptographic Secure Production Identity Framework for Everyone [SPIFFE] workload identity.) What can it do? (Admin-approved connector and skill allowlists plus Gateway-enforced **`Ask`** approval prompts—note that **`Allow if safe`** runs low-risk calls automatically and users can select sticky **`Always allow`**, so irreversible or privileged tools must be set to **`Block`**.) What did it do? (Caller, agent, and owner attribution for governed tool calls in Cloud Audit Logs.) What stays outside the sandbox? (Ephemeral, zero-credential gVisor-sandboxed execution environment behind policy-enforced Agent Gateway and Model Armor.)
   * **CFO predictability:** During the keynote, explain cost predictability at a high level and route commercial questions to the customer's account team: unified pooled monthly dollar quota on Enterprise Standard and Enterprise Plus plans (shared with eligible Gemini developer seats under your Enterprise plan), per-user pooled quota multipliers and project monthly spend limits live in Cloud Console, real-time usage visibility in Gemini Admin Console, and Google Cloud Flexible Savings Plan (FSP) commitment discounts on eligible usage. Commercial pricing and commitment schedules are provided separately in your organization's Google Cloud order form or proposal.
5. **Honest GA boundaries (five minutes, Slide 13):** State clearly what runs as of December 9, 2026 versus Q1 2027 roadmap targets (informational only and subject to change) so there are zero surprises during labs:
   * **Live as of December 9, 2026:** Gemini on web and mobile, background multi-step Tasks, live steering, parallel helper tasks, Scheduled Tasks, personal Projects, four-layer Memory, Skills, Plugins, over 65 GA and Preview connectors (with BigQuery and Custom Model Context Protocol [MCP] in Preview), Gemini Notebook for business, Gemini 4 plus opt-in Claude on Google Cloud, Gemini Admin Console, and Global data residency.
   * **Preview or Q1 2027 target roadmap (subject to change):** Personal and shared team agents (personal Preview off by default), desktop app, built-in Slack and Microsoft Teams surfaces, OpenAI models in Gemini agent, shared team Projects, United States and European Union data residency, ISO certifications, SOC and PCI DSS compliance attestations, HIPAA eligibility (requiring an executed Business Associate Agreement [BAA]), customer-managed encryption keys (CMEK), hard per-user pay-as-you-go spend caps, and multi-instance development and production support.


## Run a Day 2 migration clinic or scale workshop

Use this facilitator runbook when delivering a **30- to 40-minute single-track clinic**, a **90-minute migration clinic**, a **two-hour connector deep dive**, or a **three-hour scale and migrate workshop** (reference Slides 21, 22, 23, 29, 30, and 31 in the customer deck):

* **30- to 40-minute single-track Claude clinic (Slide 29):** Five-minute guardrail and Memory-versus-Skills framing; 25-minute hands-on Day 2B Steps 1 to 3 (or 4 and 5); 10-minute live `/` test, cleanup, and model-picker reset to **Auto**.
* **90-minute migration clinic beat sheet (Slides 21 and 29, 30, or 31):**
  1. **Triage and architecture mapping (15 minutes):** Review the 90-day usage report plus seasonal agents, separate Wave 1 direct migrations from Wave 2 coexistence and Wave 3 engineering redesigns, and run a **three-minute live conversion demo** (paste `glean_auto_mode_sample/spec.yaml` and `instructions.md`, `chatgpt_custom_gpt_sample.md`, `m365_copilot_declarative_agent_sample.json`, or open **Customize > Memory > Import with Gemini** with `claude_exported_memories_sample.md`).
  2. **Hands-on conversion lab (45 minutes):** Run Day 2B Steps 1 to 5 (plus optional IT Plugin drill), Day 2C Exercises 1 to 3, or Day 2D Exercises 1 and 2. Mixed-platform rooms can split into breakout lanes (all finish by minute 60) and provide `starter_pack/migration_samples/` to anyone without live export rights.
  3. **Live approval-gate testing and cleanup (15 minutes):** Have every participant invoke one converted Skill via `/`, confirm it stops cleanly at Phase 2 without sending email, reset the model selector back to **Auto** if Claude 5.5 was tested, and delete synthetic `Jordan Taylor` or `Cymbal Retail` Memory lines or practice Skills.
  4. **Day 2 quiz, Skills Catalog, and cutover checklist (15 minutes):** Run the four-question **Form 3** Day 2 knowledge check (five minutes), then spend 10 minutes establishing a read-only, maintainer-controlled Drive, SharePoint, or Git **Skills Catalog** using versioned folders (`v1.0/`), defining the weekly review owner who inspects `scripts/` before publishing, confirming **More options (`...`) > Replace skill**, and logging Wave 1, Wave 2, and Wave 3 cutover owners in the Day 2 scorecard.
* **Two-hour connector deep dive (Slides 21, 22, and 23):** Governance and deny-by-default policy review (15 minutes); Connector 1 live admin verification and hands-on lab (35 to 40 minutes end to end—15 to 20 minutes hands-on once pre-configured); **break (10 minutes)**; Connector 2 live verification and hands-on lab (35 to 40 minutes); cross-system Skill review, Form 3 Day 2 quiz (five minutes), and handoff (15 minutes).
* **Three-hour scale and migrate beat sheet (Slides 21 to 23 and 29 to 31):** Welcome and scope check (10 minutes, Slide 21); Day 2A enterprise connectors covering two priority systems (70 minutes—35 minutes per connector including admin verification, Slides 22 and 23); **break (10 minutes)**; Day 2B, Day 2C, or Day 2D conversion lab plus live approval testing (70 minutes, Slide 29, 30, or 31); four-question **Form 3** Day 2 quiz (five minutes) plus shared Skills Catalog, workspace cleanup, and cutover handoff (15 minutes).


## Send workshop readiness and follow-up emails

Use these three copy-pasteable templates to coordinate administrators before the session, prepare attendees without technical jargon, and drive ongoing adoption.

### Template 1: Admin pre-work kickoff (five business days before workshop; 10 business days for Microsoft 365 Entra ID or Day 2 connectors)

**Subject:** `[Action required] Admin setup for your Gemini Day 1 value workshop`

```markdown
Hi {Admin preferred name},

We're looking forward to running your Gemini Day 1 value workshop on {Workshop date} at {Start time and time zone}. Completing the environment checklist by {Deadline date} at {Deadline time and time zone} helps every attendee sign in cleanly and work against approved pilot data from minute one.

Please complete these items using the Admin setup and prerequisites guide ({Insert link to setup_gemini.md}) and return the attached one-page IT administrator readiness checklist (admin_readiness_checklist.pdf):
1. Verify your Cloud Identity Gemini Admin group carries the Security label in Google Admin Console with zero nested non-security groups, and confirm GHP Cloud Audit Logs export to your SIEM.
2. Confirm your Cloud Billing account is linked to your Global Google-Hosted Project (GHP), distribute seats to global (Global) under Plans and billing > Distribute Licenses, and assign workshop seats explicitly (keep Auto-assign off for bounded pilots).
3. Keep Pay-as-you-go usage above quota Off unless required. If enabling optional Claude 5.5 models, obtain InfoSec, Legal, and Procurement approval for partner terms, set a Project monthly spend limit and single-user quota multiplier in Cloud Console Usage & Spending before turning on Pay-as-you-go overages, toggle Claude on in Gemini Admin Console > Configurations > General > Third-party and partner models, and wait 15 minutes.
4. Set Default access for connectors = Block and keep Plugins = Off unless approved. Enable your base productivity connector (Google Workspace or Microsoft 365) in Gemini Admin Console under Library > Connectors. For pure Microsoft 365 tenants, disable Google Workspace connectors, verify the official "Gemini Enterprise" App ID (83280004-773d-476e-ae7c-ba67206b5af1), instantiate the Service Principal via PowerShell (New-MgServicePrincipal), set Assignment required = Yes for your pilot group before granting InfoSec-approved consent (or configure single-tenant Bring Your Own App), scope any Conditional Access, CAE, Token Protection, or SharePoint Unmanaged Device exceptions strictly to dedicated synthetic pilot accounts with a sunset date, then lock down Organization default tools to Block using a non-privileged pilot account before allowlisting your Workshop User Group, check Purview RMS encryption, and have fresh test accounts open OneDrive once.
5. Keep Ask approval policies active on Gmail or Outlook Create Draft (and irreversible Send, Delete, Share, and Entra directory-write tools set to Block) so attendees test real safety checks during Lab 5.
6. Inspect starter_pack archives, confirm files download cleanly under browser data loss prevention (DLP) policies paired with Tenant Restrictions (or stage approved files in a sanctioned Drive or SharePoint folder plus plain-text copies for Notebook).
7. Verify Gemini Notebook opens cleanly for a non-admin attendee.
8. Run positive and negative Day-0 smoke tests (confirming grounded read, Notebook load, blocked send denial, and unassigned user denial) and reply with your verified company sign-in link (/cid/ or Workforce Identity Federation URL) plus your standby IT contact for workshop day.
9. [Optional if Day 2 is in scope] Stage non-production sandboxes for target Day 2A connectors (BigQuery uses a dedicated pilot project, 50 GB/day quota cap, Execute Sql = Block, and time-bounded IAM roles) and ask one volunteer builder to export one live Claude, Glean, ChatGPT, or Copilot asset 48 hours ahead of time.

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
3. Download the workshop practice files (required if your workspace connectors aren't active yet, and used in Labs 5 and 6 and Gemini Notebook)—do not unzip .zip files (on Windows, do not select Extract All): {Insert your workshop practice files link}

Bring one recurring non-sensitive weekly report, meeting prep routine, or spreadsheet check you want to automate.

Thanks,
{Facilitator name}
```

### Template 3: Post-workshop follow-up and support handoff (one business day after Day 1)

**Subject:** `Resources and next steps from your Gemini Day 1 value workshop`

```markdown
Hi team,

Thanks for joining yesterday's Gemini Day 1 value workshop. You built reusable Skills, tested exact verified calculations with approval checks, automated a recurring Scheduled Task, and ran parallel project briefs.

Keep momentum going this week with three next steps:
1. Share a Skill with a teammate: open Customize > Skills, select More options (...) > Download, and publish the reviewed .zip archive (or plain-text SKILL.md) to your team's approved Skills Catalog ({Insert Skills Catalog URL}) so teammates can import it via + Add skill > Upload (or Create manually).
2. Put one recurring workflow into production (or schedule a Day 2 clinic): keep the attached one-page Attendee Quick-Reference Card handy, refine the Skill or Scheduled Task you built, and track weekly time saved against your pilot scorecard (note that unattended Scheduled Tasks pause automatically after 14 days without an interactive Gemini session and resume the next time you sign in). If your teams want to connect BigQuery, Jira, Salesforce, or ServiceNow—or migrate existing Claude, Glean, ChatGPT Enterprise, or Microsoft 365 Copilot workflows—reply to schedule a focused Day 2 Scale and Migrate clinic.
3. Use the right support path: select Send feedback inside Gemini strictly for product suggestions (not a support ticket; never attach confidential screenshots). For any bug, broken connector, or account issue that needs an investigation or timeline, contact your Gemini Administrator or IT helpdesk ({Insert Gemini Admin or IT helpdesk contact}) with your Task ID (found under More actions (...) > Show diagnostic info > Copy info) so they can open a tracked Support Case in Gemini Admin Console.

Bookmark these official guides for self-paced learning:
- Gemini user guides (web and mobile): https://docs.cloud.google.com/gemini-enterprise/client/enterprise/user
- Gemini for business release notes: https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes
- Example business use cases: https://docs.cloud.google.com/gemini-enterprise/client/enterprise/use-cases/example-use-cases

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
| Third-party models (Claude) do not appear in the model selector | Keep the room on **Auto** (Gemini 4 smart routing) and skip only the two-model comparison bullet in the **Bonus self-paced sprint** | Admin sets a project spend limit, enables Pay-as-you-go overages, toggles Claude on in Gemini Admin Console **Configurations**, and waits 15 minutes |
| Labs 2 or 3 run 10 minutes behind schedule | Have attendees upload `exec-meeting-prep.zip` (or `variance-action-check.zip` for Lab 5) from `starter_pack/backup_skills/` under **Customize > Skills > + Add skill > Upload** (15 seconds) so the whole room stays together for Labs 4 to 6 | Attendees customize their uploaded Skill manually after the session |
| BigQuery returns `403 Permission Denied` during Day 2A (Module 1) | Share screen on facilitator's sandbox tenant to finish the query demo | Verify the three project-level Identity and Access Management (IAM) roles plus dataset-scoped `bigquery.dataViewer` (via Console or `bq update --source` with Entra Group Object ID GUID for WIF), confirm `bigquery.googleapis.com` is enabled on the customer billing project, and check VPC Service Controls (VPC-SC) ingress rules |
| Day 2A SaaS connector hiccup (Atlassian grayed-out site, Salesforce IP block, Slack token drop, or Custom MCP wait) | Pivot to facilitator sandbox demo so the room stays on pace | Atlassian: verify active `.atlassian.net` site; Salesforce: check Connected App and sandbox Login IP Ranges; Slack: disconnect unused test tenants (two-token limit); Custom MCP: wait 10 minutes after saving and retry in a new task |
| Attendee lacks live Claude, Glean, ChatGPT, or Copilot export access (or pre-pulled 90-day Glean usage report) during Day 2B, 2C, or 2D | Have them use the full synthetic practice pack under `starter_pack/migration_samples/` (Steps 1 to 5 for Claude; Exercises 1 to 3 for Glean; Exercises 1 and 2 for ChatGPT and Copilot) | For production waves, have Glean Admins or Insights Moderators export 90-day usage from **Insights > Agents** ahead of time and verify Claude, ChatGPT, or Copilot export rights 48 hours prior |
| Claude, Glean, ChatGPT, or Copilot Skill upload fails safety scan, takes >15 seconds, or hits local upload restrictions | Wait up to 30 seconds for the scan to finish; if local uploads are restricted by IT policy, use IT-approved **+ Add skill > Create manually** (separate **Name**, **Description**, and Markdown body -> **Create**) with synthetic text only | Verify `SKILL.md` sits at the `.zip` root (no double folder or `__MACOSX`—on Windows, compress files inside the folder with `Ctrl+A`), use valid lowercase kebab-case `name` (64 chars max, no `--`), scrub secrets before upload, and align browser DLP allowlisting with IT |
| ChatGPT `Export Data` is missing Memory, or Copilot `declarativeAgent.json` hits SharePoint scope or ERP action limits | Use the explicit Memory prompt in Day 2D (or `chatgpt_custom_gpt_sample.md`); for Copilot, keep SharePoint files in place and log custom OpenAPI actions for Wave 3 IT review | Remember Gemini Admin Console **Site URL Filter** is connector-global and excludes personal OneDrive; use each user's live SharePoint ACLs or linked **Project** files for per-Skill scoping, and wrap proprietary ERP actions in OAuth 2.0 MCP servers in Wave 3 |
| Glean migration depends on event webhooks, `OAuth Admin` actions, or central service-account import | Focus Wave 1 on owner-uploaded Chat, Input Form, and Schedule agents so authors retain edit rights, and log webhooks or `OAuth Admin` actions for Wave 3 engineering review | Never bulk-import user agents under a central service account (locks authors to view-only); use a tightly scoped read-only Glean MCP server (`/mcp/<dedicated_readonly_server_name>`, never `/mcp/default`, scopes `MCP`, `SEARCH`, `DOCUMENTS`) for Wave 2 coexistence and route webhooks to Cloud Run, Agent Development Kit (ADK), Workspace Studio, or Power Automate |
| Duplicate alerts or sticky Claude billing after Day 2B, 2C, or 2D testing | Have attendees switch the model picker back to **Auto** immediately after testing Claude 5.5, pause source Claude schedules, and disable scheduling on migrated Glean agents | Remind attendees to delete synthetic `Jordan Taylor` and `Cymbal Retail` lines from **Memory logs** (never select **Reset**) and remove temporary practice Skills via **More options (`...`) > Delete** |
| Corporate browser policy blocks local file uploads | Never bypass corporate DLP for confidential data; connected users reference IT-staged Drive or SharePoint copies of `starter_pack/` (Labs 0 to 5), or use InfoSec-approved synthetic text in **Add text**, **Copied text**, or **Create manually** | Align corporate browser DLP allowlisting for the managed tenant URL with InfoSec before expanding cohorts |
| Lab 7 cleanup cannot delete Gmail or Outlook drafts via prompt | Tell attendees to discard test drafts directly inside **Gmail > Drafts > Discard drafts** or **Outlook > Drafts** | Expected behavior (Gmail connector omits delete-draft, and IT admins commonly block Outlook Delete tools) |


## Deliver the Gemini Notebook RFP guardrail (before the quiz)

During the 10-minute **Gemini Notebook** closeout sprint (`sample_rfp_cymbal_retail.pdf`), explicitly remind attendees that **Q1 2027 roadmap targets**—including United States and European Union regional data residency, SOC 2, ISO 27001, PCI DSS attestations, HIPAA eligibility, and customer-managed encryption keys (CMEK)—must be flagged as **future roadmap gaps (subject to change)** rather than confirmed December 2026 general availability capabilities.

## Run the five-question Day 1 workshop quiz

Keep the screen paused on Slide 24 (or press `B` to blank the screen) while reading these five questions aloud, then advance to Slide 25 to recap the answers—or share **Form 2** from `starter_pack/intake_and_quiz_template.md` as a live Google Form or Microsoft Form (identical wording; balanced answer key `Q1=B, Q2=C, Q3=A, Q4=D, Q5=C`), followed by **Form 4** at Day 30:

1. **Question 1—From chat to autonomous delegation:** What is the biggest difference between using a traditional AI chatbot and delegating a task to Gemini?
   * A) You must stay on the browser tab and prompt every step manually.
   * **B)** *(Correct)* You give Gemini a multi-step objective, and it plans the steps, runs connected tools and exact calculations in an isolated cloud workspace even after you close your laptop, and returns finished deliverables.
   * C) You can only search public websites without connecting internal apps.
   * D) Every workflow requires writing custom programming code before starting.
2. **Question 2—Turning repeatable work into team value:** Your team prepares the same cross-system executive status report every Monday morning. What is the fastest Day 1 way to standardize and automate it in Gemini?
   * A) Copy and paste a 10-paragraph master prompt into a new chat every Monday.
   * B) Submit an engineering ticket to build a standalone custom web application.
   * **C)** *(Correct)* Complete the workflow once in a task, save it as a reusable Skill, share the exported `.zip` with teammates, and automate weekly runs with a Scheduled Task (after confirming Settings > Personal > Timezone).
   * D) Export all company emails to a static archive each weekend.
3. **Question 3—Zero-trust security and human oversight:** How does Gemini protect sensitive credentials and prevent unapproved external actions when analyzing data or calling business apps?
   * **A)** *(Correct)* Each task runs in an isolated cloud workspace with no access to your passwords or sign-in credentials, and admin-governed write actions pause for your explicit human approval (select Not now or Deny to revise, or Allow or Allow once to proceed—never Always allow).
   * B) It stores raw employee sign-in tokens directly inside the task workspace.
   * C) It lets the AI automatically approve and send external emails on its own.
   * D) It disables all write connectors permanently across the entire organization.
4. **Question 4—Memory versus Projects:** How do you combine Memory and Projects to eliminate repeated setup across your weekly work?
   * A) Put every company document into Memory and delete your Projects each week.
   * B) Re-type your role, manager, and formatting preferences at the top of every prompt.
   * C) Memory cannot be edited or deleted once Gemini learns a preference.
   * **D)** *(Correct)* Save standing personal preferences (such as formatting rules and audience) in Memory, and group shared reference documents for a specific initiative inside a Project.
5. **Question 5—Grounded synthesis with Gemini Notebook for business:** When is **Gemini Notebook for business** the best tool to open inside Gemini on web?
   * A) When you want to run a scheduled Monday email triage job automatically.
   * B) When you want Gemini to modify live records inside Salesforce or ServiceNow.
   * **C)** *(Correct)* When you need source-grounded answers with interactive inline citations, Mind Maps, and Audio or Video Overviews anchored to a curated set of documents.
   * D) When you want to browse open web trends without any uploaded sources.

**Closing support cue after Q5:** Remind attendees to capture their **Task ID** under **More actions (`...`) > Show diagnostic info > Copy info** whenever contacting their **Gemini Administrator** to open a tracked **Support Case** in **Gemini Admin Console**.

### Run the four-question Day 2 knowledge check (for Day 2 clinics)

Share **Form 3** from `starter_pack/intake_and_quiz_template.md` (or read these four identical multiple-choice questions aloud during the final 15 minutes of a Day 2 clinic; balanced answer key `Q1=B, Q2=D, Q3=A, Q4=C`):

1. **Question 1—Day 2A least-privilege governance:** Which tool policy settings establish deny-by-default governance before enabling a new Day 2 connector (such as BigQuery or Custom MCP)?
   * A) Set Organization = Allow and Access for new tools = Allow, and leave Execute Sql open.
   * **B)** *(Correct)* Set Organization = Block and Access for new tools = Block first, scope approved read or Ask rules to your pilot group, and keep Execute Sql and destructive tools set to Block for read-only pilots.
   * C) Turn off Memory for all users and rely only on prompt instructions.
   * D) Register internal MCP servers with Authentication: None so users skip OAuth sign-in.
2. **Question 2—Day 2B scrubbing and Memory versus Skills:** Before moving an exported Claude Memory file, Project, Custom GPT, or Glean Workflow into Gemini, what must you do first, and where do multi-step checklists belong?
   * A) Upload raw exports immediately without opening them and paste long checklists into Memory.
   * B) Rename every export file to `.pdf` and turn on third-party models without a spend cap.
   * C) Share exports publicly to test whether browser DLP is active.
   * **D)** *(Correct)* Inspect and scrub credentials, private webhook URLs, stale trivia, and regulated records on an IT-managed device first, keep Memory lean for personal style rules, and package multi-step checklists into Skills.
3. **Question 3—Day 2C Glean triage and edit ownership:** Why should business workflow owners import or save their own converted Skills after a 90-day plus seasonal usage triage rather than having IT bulk-import every legacy agent under one central service account?
   * **A)** *(Correct)* Triage removes dormant bot sprawl first, and owner-created Skills preserve direct edit rights for the teams maintaining them (central service-account imports lock original authors into view-only access).
   * B) Central accounts cannot view Gemini Admin Console.
   * C) Gemini blocks Skills uploaded by administrators.
   * D) Skills cannot be downloaded or shared in a read-only Skills Catalog.
4. **Question 4—Day 2D ChatGPT or Copilot and Wave 2 or Wave 3 architecture:** A migrated Glean Workflow JSON, Custom GPT, or Microsoft 365 Copilot declarative agent references a proprietary internal OpenAPI webhook or shared-admin API. How should you handle it on Day 2?
   * A) Paste the shared API key directly into Gemini chat so the Skill can call it.
   * B) Disable human approval gates and use Glean's `/mcp/default` endpoint with broad write scopes.
   * **C)** *(Correct)* Keep Microsoft 365 files in place, flag the proprietary API in an Admin follow-up required table for Wave 3 OAuth 2.0 MCP wrapping instead of invoking it, and enforce read-only allowlists plus a 30- to 90-day sunset on any Wave 2 Glean MCP bridge.
   * D) Relocate every SharePoint document out of Microsoft 365 before testing.


## Capture afternoon use cases and score Day 1 and Day 2 outcomes

During the **optional afternoon build sprint** (or async post-workshop follow-up after a half-day session—never double-booked into the 2:35-3:00 closeout block), guide teams to select **three to five pilot use cases** using this scorecard template. For Zero-Connector Fallback teams, build the Skill on uploaded non-sensitive exports in Stage 2, schedule a weekly Web Search intelligence brief with a conversational approval pause in Stage 3, and log connector approval as a Week 1 IT follow-up (`Partial` status):

| Use case name and business owner | Target systems (Base and Day 2) | Day 1 pattern (Task, Skill, Schedule, Project, or Notebook) | Approval check required | Baseline time versus target outcome | Pilot status (Working, Partial, Blocked) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *Example: Monday Executive Business Review* | *Workspace or Microsoft 365 and BigQuery* | *Reusable Skill and Monday 8 AM Scheduled Task* | *Allow once before drafting stakeholder email* | *Illustrative example (not a guaranteed outcome): four hours manual reduced to a 15-minute review* | *Working* |
| *Customer use case 1* | | | | | |
| *Customer use case 2* | | | | | |
| *Customer use case 3* | | | | | |

When running a **Day 2 migration clinic**, track legacy Claude, Glean, ChatGPT Enterprise, and Microsoft 365 Copilot assets using this cutover scorecard:

| Legacy asset and source | Business owner | 90-day runs (or seasonal) | Wave (1, 2, 3, or Retire) | Gemini target pattern | Legacy schedule paused and target cutover |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *Example: QBR Account Briefing (Glean Auto)* | *Commercial Operations Lead* | *Quarterly (seasonal)* | *Wave 1 (Direct)* | *Owner Skill (`qbr-account-briefing-builder`) in Skills Catalog* | *Paused in Glean; cutover Week 2* |
| *Legacy asset 1* | | | | | |
| *Legacy asset 2* | | | | | |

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
