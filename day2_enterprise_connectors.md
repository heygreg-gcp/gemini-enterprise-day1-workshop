# Day 2A: Enterprise connectors

**Audience:** Customer administrators, data analysts, operations leads, and engineering teams extending Day 1 value beyond Google Workspace or Microsoft 365
**Prerequisites:** Base Day 1 setup completed and target Day 2 connector enabled in [Gemini Admin Console](https://gemini.admin.google.com)
**Last updated:** December 15, 2026

## Extend Day 1 value with enterprise system connectors

Once attendees master core delegation on Google Workspace or Microsoft 365, connect one or two targeted operational systems that match their highest-value team workflows. Every Day 2A connector module works through the same Model Context Protocol (MCP), Agent Gateway, per-user OAuth permissions, and human approval model—no bulk data mirroring or separate agent silos required. (Looking to move existing work from Claude, Glean, ChatGPT Enterprise, or Microsoft 365 Copilot instead? Return to [Day 2: Scale and migrate](day2_overview.md) and open [Day 2B: Migrate from Claude](day2_migrate_claude.md), [Day 2C: Migrate from Glean](day2_migrate_glean.md), or [Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot](day2_migrate_chatgpt_copilot.md).)

The following table helps facilitators choose the right connector module for each customer audience (15 to 20 minutes hands-on per pre-configured connector, or 35 to 40 minutes end to end with live admin verification; roadmap targets are informational only, subject to change without notice, and are not purchasing commitments):

| Connector module | Target persona | Primary business outcome | Launch status (December 2026) |
| :--- | :--- | :--- | :--- |
| **Module 1: BigQuery (first-party connector)** | Merchandising, Finance, Analytics, Operations | Run live SQL queries and blend structured warehouse key performance indicators (KPIs) with unstructured docs and policies | Public Preview (first-party connector) |
| **Module 2: Atlassian MCP (Jira and Confluence)** | Product, Engineering, IT, Project Management Office (PMO) | Triage open tickets, cross-reference runbooks, and draft status updates or new issues behind approval gates | General availability (GA; use Atlassian MCP v2) |
| **Module 3: Salesforce** | Sales, Account Teams, Revenue Operations | Prepare account briefings, inspect pipeline health, and draft customer relationship management (CRM) follow-up notes with approval checks | GA (plus partner Salesforce plugin) |
| **Module 4: ServiceNow** | IT Operations, Service Desk, Security | Correlate open incidents against runbooks, summarize Service Level Agreement (SLA) risk, and draft ticket updates behind approval gates | GA (per-user OAuth) |
| **Module 5: Slack** | Cross-functional teams on Slack | Synthesize channel threads with email and docs to track blockers and action items | GA connector (built-in Slack surface targeting Q1 2027, subject to change) |
| **Module 6: Bring-your-own Custom MCP** | Platform Engineering, Cloud Architects | Connect proprietary internal APIs or Google remote MCP servers (such as Cloud Storage MCP) behind OAuth | Preview |


## Module 1: BigQuery live data and policy checks

**Best for:** Retail, consumer packaged goods (CPG), Finance, and Operations teams waiting days for analysts to pull numbers into spreadsheets.

### Admin setup (five minutes)

1. In Gemini Admin Console, enable the **BigQuery** connector and enter the **Billing Project ID** of the customer Google Cloud project holding the target dataset (your Google-Hosted Project [GHP] does not store warehouse data or run BigQuery jobs). Enable `bigquery.googleapis.com` in that project (`gcloud services enable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"`, which activates the managed remote BigQuery MCP endpoint automatically—the older `gcloud beta services mcp enable` command was removed in Google Cloud SDK 581.0.0).
2. Select **Manage access**, lock down the **Organization** default (`Set all tools = Block` and `Access for new tools = Block`) first, then under **Groups > Workshop User Group** (keeping `Access for new tools = Block`) configure per-tool policies across the nine BigQuery tools (**Cancel Job** defaults to **Block**, alongside **Execute Sql**, **Execute Sql Readonly**, **Get Dataset Info**, **Get Job**, **Get Query Results**, **Get Table Info**, **List Dataset Ids**, and **List Table Ids**). **Mandatory read-only guardrail:** Set **`Execute Sql = Block`** (permitting only **`Execute Sql Readonly`** and metadata read tools) for read-only workshop analytics—leaving `Execute Sql` set to `Ask` allows sticky **`Always allow`** approvals to run data-modifying DDL or DML statements:

![Gemini Admin Console BigQuery access modal showing Organization and group scoping options and all nine BigQuery tools with Cancel Job blocked and per-tool Allow, Allow if safe, Ask, and Block controls](images/30_gac_bigquery_manage_access.png)

3. Grant workshop attendees least-privilege Identity and Access Management (IAM) roles (using `group:<email>` for Cloud Identity, or `principalSet://iam.googleapis.com/locations/global/workforcePools/<POOL_ID>/group/<ENTRA_GROUP_OBJECT_ID_GUID>` for Workforce Identity Federation [WIF]—always use the Entra Group Object ID GUID rather than a display name):
   * **Project level:** `roles/bigquery.jobUser`, `roles/mcp.toolUser`, and `roles/serviceusage.serviceUsageConsumer`.
   * **Dataset level only (never project-wide):** Grant `roles/bigquery.dataViewer` strictly on your target workshop dataset so attendees cannot read unrelated warehouse tables. Use ``GRANT `roles/bigquery.dataViewer` ON SCHEMA ...`` for Cloud Identity groups, or use BigQuery **Sharing > Permissions** or `bq update --source` for WIF `principalSet://...` principals (BigQuery SQL `GRANT` does not accept `principalSet://` identifiers).
4. Synthetic dataset and mandatory cloud financial operations (FinOps) guardrail: run `starter_pack/setup_bigquery_demo.sql` strictly in a **dedicated, isolated pilot project** (never a shared production project running extract, transform, and load [ETL] or business intelligence [BI] service accounts). The script copies Google's public `bigquery-public-data.thelook_ecommerce` tables with 30-day table auto-expiration, `--location=US`, time-bounded IAM expiry conditions, commented-out Track A `GRANT` instructions, and full teardown commands. Have an admin holding `roles/servicemanagement.quotaAdmin` cap BigQuery **Query usage per day per user** (`QueryUsagePerUserPerDay`) at 50 GB in Google Cloud Console under **IAM & Admin > Quotas & System Limits**.

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on **BigQuery**, and complete your work account sign-in (Cloud Identity Google account, or WIF federated sign-in where configured for your tenant).
2. **Warm-up query:** Run a live natural-language warehouse question:
   `Using our connected BigQuery dataset, calculate the most recent full week's total orders, total revenue, average order value, and return rate compared to the prior week present in the dataset. Show the SQL you ran and format numbers per my Memory preferences.`
3. **Cross-source synthesis (high-impact Day 2 unlock):** Blend structured BigQuery data with an unstructured policy document in Drive or SharePoint:
   `Identify the top three product categories or segments exceeding our return or variance threshold in BigQuery over the most recent 30 days of data in the dataset, cross-reference them against our policy document and regional status notes in Drive or OneDrive, and build a one-page action plan with an interactive HTML chart.`
4. **Package as a reusable Skill:** Prompt Gemini to save this BigQuery-plus-Docs workflow as a reusable Skill so business leaders can re-run it weekly without writing SQL.

**Known watch-outs:**
* BigQuery returns `403 Permission Denied` if any of the three project-level IAM roles is missing on the billing project, if dataset-level `roles/bigquery.dataViewer` is missing on the target dataset, if `bigquery.googleapis.com` is not enabled on the billing project, or if the connector points to the GHP ID instead of the customer's billing project.
* **VPC Service Controls (VPC-SC):** If your customer BigQuery project sits inside a VPC-SC perimeter, calls from the external GHP return `403 PERMISSION_DENIED` unless a VPC-SC ingress policy permits your pilot principals and agent identity to call `bigquery.googleapis.com` MCP methods (or run December pilots in an isolated non-perimeter sandbox project containing **synthetic data only—never copy production data out of a VPC-SC perimeter**).


## Module 2: Atlassian MCP sprint and incident triage

**Best for:** Product managers, engineering leads, and PMO teams reconciling Jira backlogs with Confluence specs and email updates.

### Admin setup (three minutes)

1. In Gemini Admin Console, enable **Atlassian MCP** targeting a **non-production Atlassian sandbox site** for write tests (supports 127 Jira and Confluence actions across read and write; lock down **Organization** defaults to **`Block`** and **Access for new tools = `Block`** first, then under **Workshop User Group** choose **Read only** or keep approved write actions gated by **`Ask`** and destructive delete tools set to **`Block`**).
2. **Important:** Always use **Atlassian MCP (v2)**. Remove the deprecated Rovo connector if you previously configured it.
3. You don't need a separate Atlassian OAuth app registration or client secret; attendees sign in directly with their own Atlassian Cloud accounts (if your organization enforces Atlassian **App Access Rules** or **Atlassian Guard IP Allowlists**, confirm Gemini is permitted first without relaxing production IP restrictions).

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on **Atlassian MCP**, and authorize your Atlassian Cloud site.
2. **Triage and synthesis prompt:**
   `List all open high-priority Jira issues assigned to my team (or updated in the last seven days), cross-reference them with related Confluence design docs or runbooks, and produce a Sprint Risk Table showing blocker owners, stale items over five days, and recommended next steps.`
3. **Approval gate write test:**
   `Based on the top blocker identified in that Sprint Risk Table, draft a follow-up Jira comment requesting an updated estimated completion date and link the matching Confluence page. Wait for my approval before posting anything to Jira.`
4. Review the **"Agent needs your permission"** card. Select **Not now** (or **Deny**) to test safely without writing, or select **Allow** on a sandbox issue to confirm live write-back.

**Known watch-out:** If the site dropdown is disabled (grayed out) during Atlassian OAuth consent, the attendee signed in with an Atlassian account that does not belong to an active `.atlassian.net` site.


## Module 3: Salesforce deal inspection and account prep

**Best for:** Sales representatives, account executives, and revenue operations teams preparing for pipeline reviews and customer quarterly business reviews (QBRs).

### Admin setup (five minutes)

1. In Gemini Admin Console, enable the **Salesforce** connector pointing strictly to a **Salesforce Sandbox** instance for December non-regulated pilots (enable the partner **Salesforce** plugin under **Plugins** only after InfoSec and Legal approve partner terms). In Salesforce, set Connected App **Permitted Users = `Admin approved users are pre-authorized`** scoped to your pilot profile or permission set, and verify sandbox **Login IP Ranges** allow Agent Gateway's dynamic cloud IPs—never relax production Salesforce Login IP Ranges for a pilot.
2. Open **Manage access**, lock down **Organization** defaults to **`Block`** and set **Access for new tools = `Block`** on both Organization and Workshop User Group, then explicitly verify that CRM write actions are set to **`Ask`** (and destructive delete tools to **`Block`**) for your Workshop User Group rather than assuming defaults.

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on **Salesforce**, and sign in with your Salesforce credentials.
2. **Account briefing prompt:**
   `Pull my top three open opportunities closing this quarter from Salesforce, cross-reference recent customer email threads and meeting notes from my connected productivity suite, and generate an Executive Deal Inspection Table highlighting close risk, missing executive alignment, and next steps.`
3. **Governed CRM hygiene prompt:**
   `Draft updated Next Steps notes for the highest-risk opportunity based on our most recent customer email thread, and pause for my approval before updating the Salesforce record.`

**Checkpoint:** Gemini blends live CRM fields with recent emails and pauses at an approval card before writing to Salesforce.


## Module 4: ServiceNow incident correlation and briefs

**Best for:** IT operations, enterprise support, and service desk teams reducing mean time to resolution.

### Admin setup (five minutes)

1. In Gemini Admin Console, enable **ServiceNow** targeting strictly a **sub-production or dev instance** for December pilots.
2. In ServiceNow **System OAuth > Application Registry**, create an **OAuth API endpoint for external clients** using the **Authorization Code** grant type, redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`, and least-privilege **OAuth Auth Scopes** paired with ServiceNow **Table Access Control Lists (ACLs)** (no shared integration service account is required; confirm sub-production IP access rules permit dynamic Google Cloud egress without relaxing production IP allowlists, set short token lifetimes, and rotate or revoke pilot Client Secrets after the workshop), then copy the resulting **Client ID**, **Client Secret**, and **Instance URL** back into the ServiceNow connector settings in Gemini Admin Console.
3. Open **Manage access**, lock down **Organization** defaults to **`Block`** and **Access for new tools = `Block`**, and select **Read only** or keep ticket write actions gated by **`Ask`** (and delete tools set to **`Block`**) for your Workshop User Group.

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on **ServiceNow**, and complete per-user sign-in.
2. **Incident briefing prompt:**
   `Query ServiceNow for open Priority 1 and Priority 2 incidents from the past 72 hours, group them by root-cause pattern, check my connected Drive or SharePoint knowledge base for matching remediation runbooks, and generate a shift-handoff report.`
3. **Governed ticket update prompt:**
   `Draft an internal work note on the oldest open incident summarizing the recommended remediation steps from our runbook, and ask for my approval before posting.`


## Module 5: Slack cross-channel thread synthesis

**Best for:** Organizations running active project coordination in Slack alongside Google Workspace or Microsoft 365.

### Admin setup (three minutes)

1. In Gemini Admin Console, enable the **Slack** connector (approve the app in Slack **App Management** if workspace admin approval is required; keep the partner **Slack** plugin **Off** until InfoSec and Legal approve partner terms). Open **Manage access**, lock down **Organization** defaults to **`Block`** and **Access for new tools = `Block`**, and set channel-posting and message-sending tools strictly to **`Block`** for read-only pilots (or **`Ask`** only on isolated non-production test channels). **Slack Connect caution:** Instruct attendees never to query or post in externally shared **Slack Connect** channels during December pilots.
2. Note the December 2026 GA boundary: the Slack connector reads and acts on Slack channels (respecting each user's private channel and direct message visibility) from Gemini on web and mobile at GA; invoking Gemini and shared team agents directly inside Slack targets Q1 2027 (informational target, subject to change).

### End-user hands-on exercise (15 minutes)

1. Open **Customize > Connectors**, select **Connect** on **Slack**, and authorize your Slack workspace.
2. **Channel rollup prompt:**
   `Summarize the last seven days of decisions, unresolved questions, and owners across my key project Slack channels, compare them against our most recent project tracker document, and highlight any contradictions or unassigned action items.`

**Known watch-out:** Slack enforces a limit of two active OAuth tokens per user, workspace, and OAuth client; connecting the same user across a third separate Gemini instance invalidates older tokens.


## Module 6: Bring-your-own Custom MCP server (Preview)

**Best for:** Platform architects and engineering teams proving Gemini can reach internal APIs, proprietary databases, or Google Cloud remote MCP servers without moving data out of customer control.

### Admin setup (10 minutes, using Google Cloud Storage remote MCP)

1. In a customer Google Cloud project (not the GHP), enable `storage.googleapis.com` (`gcloud services enable storage.googleapis.com --project="$PILOT_PROJECT_ID"`, which activates the managed remote Cloud Storage MCP endpoint automatically). Create a dedicated pilot bucket containing one synthetic test policy file.
2. Grant workshop attendees least-privilege IAM roles (never grant project-wide `roles/storage.admin` for read-only demos):
   * **Bucket level only:** Grant `roles/storage.objectViewer` strictly on your dedicated workshop bucket (`gs://<WORKSHOP_BUCKET>`).
   * **Project level:** Grant `roles/mcp.toolUser` and `roles/serviceusage.serviceUsageConsumer` (plus an optional custom role with strictly `storage.buckets.list` and `storage.buckets.get` only if attendees need to enumerate project buckets).
3. Create an OAuth 2.0 Web Application client matching your identity model:
   * **Google Workspace or Cloud Identity accounts:** Under **Google Auth Platform > Clients**, create an **Internal** OAuth 2.0 Web Application client with Authorized Redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect` (note: Google Auth Platform OAuth authenticates Google Accounts, not pure Entra ID or Okta WIF-only principals without Google accounts).
   * **Pure Microsoft Entra ID or Okta WIF shops (no Google accounts):** Use a custom MCP server hosted on Cloud Run or Google Kubernetes Engine (GKE) configured with an **Entra ID or Okta OAuth 2.0 App Registration** (redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`) that exchanges user tokens via Security Token Service (STS) and WIF—or test Google Cloud Storage remote MCP with a Cloud Identity pilot account.
4. In Gemini Admin Console (**Library > Connectors**), select **+ Add MCP Server** and register the **Custom MCP server** (`https://storage.googleapis.com/storage/mcp`) with **Authentication: OAuth 2.0** (never register internal servers with **None**), your vaulted OAuth Client ID and Secret (rotate or revoke pilot secrets after the workshop), **Enable PKCE Support** checked, **Use HTTP Basic Authentication** unchecked, read-only scope `https://www.googleapis.com/auth/devstorage.read_only`, Authorization URL `https://accounts.google.com/o/oauth2/v2/auth?access_type=offline&prompt=consent`, and Token URL `https://oauth2.googleapis.com/token`. Under **Skills (Optional)**, admins can attach up to five reviewed `.zip` Skills (up to 500 KiB each) telling Gemini how to shape arguments for the connector (apply IT prompt and code review before attaching connector-wide Skills). Under **Manage access**, enforce a strict **deny-by-default allowlist**: set **Organization** defaults to **`Set all tools = Block`** and **`Access for new tools = Block`**, then under **Groups > Workshop User Group** start from **`Set all tools = Block`** and **`Access for new tools = Block`** and explicitly allow only read tools (`read_object`, `list_objects`, and `get_object_metadata`) so all write and delete tools remain **`Block`**, then wait 10 minutes before testing:

![Gemini Admin Console Add MCP server modal showing Name, Server URL, None and OAuth 2.0 authentication options, and optional Skill archive upload](images/11_gac_add_mcp_server.png)

### End-user hands-on exercise (15 minutes)

1. Open **Customize > Connectors**, select **Connect** on your registered Custom MCP connector, and complete OAuth sign-in.
2. **Tool discovery and execution prompt:**
   `Use our connected Custom MCP server to read the sample policy file inside gs://<WORKSHOP_BUCKET> (replace with your pilot bucket name), and summarize the key rules alongside an action checklist.`

**Known watch-outs:**
* Custom MCP is in Preview as of December 2026 (subject to Pre-GA terms). Cloud Storage remote MCP `read_object` enforces an 8 MiB per-object read limit.
* If the first Cloud Storage MCP call returns a transient token-delegation error immediately after connecting, start a new task and retry.
* **VPC-SC, inbound hardening, and static egress:** If your pilot project uses VPC Service Controls, configure a VPC-SC ingress policy for `storage.googleapis.com` MCP calls (or use a non-perimeter sandbox project containing **synthetic data only—never copy production data out of a VPC-SC perimeter**). Gemini does not yet offer a static outbound IP for Agent Gateway; for custom MCP servers hosted on Cloud Run or GKE, enforce inbound OAuth 2.0 or OpenID Connect (OIDC) JSON Web Token (JWT) validation (verifying `iss`, `aud`, `exp`, and scopes), front endpoints with Cloud Armor Web Application Firewall (WAF) rules, apply strict outbound anti-server-side request forgery (SSRF) allowlists, and route egress to private downstream APIs via Direct Virtual Private Cloud (VPC) Egress and Cloud Network Address Translation (NAT), Cloud Virtual Private Network (VPN), or Cloud Interconnect.


## Technical addendum: Code-backed Skills and automation internals

**Audience:** Data analysts, developers, platform engineers, and security reviewers who want to inspect how Lab 5 runs verified calculations and enforces zero-trust isolation under the hood.

Everyday employees do not need to write or read code to get exact numbers in Lab 5. When a user asks Gemini to verify numbers rather than estimate arithmetic, Gemini writes and executes a Python calculation script inside an isolated cloud sandbox, checks the results, and outputs editable spreadsheets and interactive dashboards.

### Inspect and bundle deterministic scripts inside a Skill

Technical teams that standardize high-stakes financial, inventory, or compliance workflows should inspect and pin reviewed Python scripts directly inside a Skill archive so every run invokes the exact same calculation code rather than ad-hoc generated code:

1. Download the pre-built reference archive `starter_pack/backup_skills/variance-action-check.zip` (or open a Skill you created in Lab 5 under **Customize > Skills > Files**).
2. Inspect the standard Skill bundle structure:
   * `SKILL.md`: Plain-English workflow rules, phase boundaries, input expectations, CLI invocation syntax, and approval-gate instructions.
   * `scripts/compute_variance.py`: A zero-dependency Python script using `decimal.Decimal` arithmetic (`ROUND_HALF_UP`, zero floating-point drift) that parses both `.xlsx` and `.csv` workbooks (including UTF-8 BOM, currency formatting, accounting negatives, zero targets, and column aliases) and computes exact dollar variance, percentage variance, exclusion filters, and threshold flags (`<-10.00%`).
   * `TEST.md` (when auto-generated by Gemini): Verification test cases documenting expected outputs and edge cases.
3. Review or update calculation logic in `scripts/compute_variance.py`, re-zip the folder, and distribute it to teammates using **Customize > Skills > + Add skill > Upload** (or update an existing Skill in place via **More options (`...`) > Replace skill**).

### Verify the zero-trust security boundary for CISO and IT reviews

The following architectural controls separate untrusted code execution from enterprise credentials and high-consequence actions:

* **Ephemeral, zero-credential gVisor-sandboxed environment:** Every task executes inside a disposable gVisor isolated security container that holds zero user OAuth tokens, API keys, or service-account secrets.
* **Cryptographic agent identity and policy-enforced gateway:** Each agent receives a unique Secure Production Identity Framework for Everyone (SPIFFE) workload identity, and all external tool calls route through **Agent Gateway**, which injects user-scoped credentials only after checking administrator allowlists and **Model Armor** prompt-injection screening. Disabled connectors are blocked by default; for enabled third-party connectors, administrators must explicitly switch **Organization** defaults, **Access for new tools**, and sensitive write tools from `Allow` to `Ask` or `Block`.
* **Gateway-enforced versus prompt-level approval controls:** When a connector write tool is set to **`Ask`** in Gemini Admin Console, the approval card executes outside the untrusted sandbox so generated code cannot trigger, forge, or bypass a human approval decision. Review three approval-control distinctions during security assessments:
  1. Users can select sticky **`Always allow`** on an **`Ask`** prompt (bypassing future prompts for that tool); therefore, always set truly irreversible or privileged tools (such as Entra directory writes, `Outlook Send Mail`, `Delete`, `Cancel Job`, and `delete_bucket`) to **`Block`**.
  2. **`Allow if safe`** executes actions classified as low-risk automatically without pausing.
  3. A Skill's Phase 2 chat pause is prompt-guided unless backed by a connector-level **`Ask`** policy in Gemini Admin Console. Cloud Audit Logs record governed tool calls with caller, agent, and owner attribution in the GHP (confirm GHP Security Information and Event Management [SIEM] audit-log export setup with your Google onboarding engineer).
