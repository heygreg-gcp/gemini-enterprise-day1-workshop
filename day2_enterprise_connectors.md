# Day 2A: Enterprise connectors

**Audience:** Customer administrators, data analysts, operations leads, and engineering teams extending Day 1 value beyond Google Workspace or Microsoft 365
**Prerequisites:** Base Day 1 setup completed and target Day 2 connector enabled in [Gemini Admin Console](https://gemini.admin.google.com)
**Last updated:** December 28, 2026

## Extend Day 1 value with enterprise system connectors

Once attendees master core delegation on Google Workspace or Microsoft 365, connect one or two targeted operational systems that match their highest-value team workflows. Every Day 2A connector module works through the same Model Context Protocol (MCP), Agent Gateway, per-user OAuth permissions, and human approval model—no bulk data mirroring or separate agent silos required. (Looking to move existing work from Claude, Glean, ChatGPT Enterprise, or Microsoft 365 Copilot instead? Return to [Day 2: Scale and migrate](day2_overview.md) and open [Day 2B: Migrate from Claude](day2_migrate_claude.md), [Day 2C: Migrate from Glean](day2_migrate_glean.md), or [Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot](day2_migrate_chatgpt_copilot.md).)

The following table helps facilitators choose the right connector module for each customer audience (15 to 20 minutes hands-on per pre-configured connector, or 35 to 40 minutes end to end with live admin verification; roadmap targets are informational only, subject to change without notice, and are not purchasing commitments):

| Connector module | Target persona | Primary business outcome | Launch status |
| :--- | :--- | :--- | :--- |
| **Module 1: BigQuery (first-party connector)** | Merchandising, Finance, Analytics, Operations | Run live SQL queries and blend structured warehouse key performance indicators (KPIs) with unstructured docs and policies | Public Preview (first-party connector) |
| **Module 2: Atlassian MCP (Jira and Confluence)** | Product, Engineering, IT, Project Management Office (PMO) | Triage open tickets, cross-reference runbooks, and draft status updates or new issues behind approval gates | General availability (GA; use Atlassian MCP v2) |
| **Module 3: Salesforce** | Sales, Account Teams, Revenue Operations | Prepare account briefings, inspect pipeline health, and draft customer relationship management (CRM) follow-up notes with approval checks | GA (plus partner Salesforce plugin) |
| **Module 4: ServiceNow** | IT Operations, Service Desk, Security | Correlate open incidents against runbooks, summarize Service Level Agreement (SLA) risk, and draft ticket updates behind approval gates | GA (per-user OAuth) |
| **Module 5: Slack** | Cross-functional teams on Slack | Synthesize channel threads with email and docs to track blockers and action items | GA connector (check [release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for built-in Slack surface) |
| **Module 6: Bring-your-own Custom MCP** | Platform Engineering, Cloud Architects | Connect proprietary internal APIs or Google remote MCP servers (such as Cloud Storage MCP) behind OAuth | Preview |
| **Module 7: Snowflake MCP and Retail ERP** | Retail, CPG, Supply Chain, Finance Analytics | Query Snowflake-managed MCP servers behind OAuth 2.0 + PKCE, or connect built-in **Oracle NetSuite (GA)**, **Shopify (Preview)**, or SAP and Workday MCP wrappers | Custom MCP Preview; NetSuite GA; Shopify Preview |


## Module 1: BigQuery live data and policy checks

**Best for:** Retail, consumer packaged goods (CPG), Finance, and Operations teams waiting days for analysts to pull numbers into spreadsheets.

### Admin setup (five to ten minutes)

Every Google Cloud configuration below pairs **Option A (Click-through Google Cloud Console)** with **Option B (Command line)** so both console-first IT administrators and automation engineers follow the exact same least-privilege guardrails:

1. **Enable the BigQuery API on the customer Google Cloud project holding the target dataset** (your Google-Hosted Project [GHP] does not store warehouse data or run BigQuery jobs; enabling `bigquery.googleapis.com` activates the managed remote BigQuery MCP endpoint automatically—the older `gcloud beta services mcp enable` command was removed in Google Cloud SDK 581.0.0):
   * **Option A (Click-through Google Cloud Console):** Select your dedicated pilot Google Cloud project, open **APIs & Services > Library**, search for **BigQuery API**, and select **Enable** (confirm the status displays **API Enabled** and `Service name: bigquery.googleapis.com`).
   * **Option B (Command line):** Run `gcloud services enable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"`.

The following Google Cloud Console **BigQuery API** product details view confirms `bigquery.googleapis.com` is enabled on your pilot project:

![Google Cloud Console BigQuery API product details screen showing API Enabled status and Service name bigquery.googleapis.com](images/41_gcp_bigquery_api_enable.png)

2. **Enable and harden the BigQuery connector in Gemini Admin Console:** Open **Library > Connectors**, enable **BigQuery**, enter your customer Google Cloud **Billing Project ID**, then select **Manage access**. Lock down the **Organization** default (`Set all tools = Block` and `Access for new tools = Block`) first, then under **Groups > Workshop User Group** (keeping `Access for new tools = Block`) configure per-tool policies across the nine BigQuery tools (**Cancel Job** defaults to **Block**, alongside **Execute Sql**, **Execute Sql Readonly**, **Get Dataset Info**, **Get Job**, **Get Query Results**, **Get Table Info**, **List Dataset Ids**, and **List Table Ids**). **Mandatory read-only guardrail:** Set **`Execute Sql = Block`** (permitting only **`Execute Sql Readonly`** and metadata read tools) for read-only workshop analytics—leaving `Execute Sql` set to `Ask` allows sticky **`Always allow`** approvals to run data-modifying DDL or DML statements:

![Gemini Admin Console BigQuery access modal showing Organization and group scoping options and all nine BigQuery tools with Cancel Job blocked and per-tool Allow, Allow if safe, Ask, and Block controls](images/30_gac_bigquery_manage_access.png)

3. **Grant minimal project-level Identity and Access Management (IAM) roles with a time-bounded expiry condition** (use `group:<email>` for Cloud Identity, or `principalSet://iam.googleapis.com/locations/global/workforcePools/<POOL_ID>/group/<ENTRA_GROUP_OBJECT_ID_GUID>` for Workforce Identity Federation [WIF]—always use the Entra Group Object ID GUID rather than a display name):
   * **Option A (Click-through Google Cloud Console):** Open **IAM & Admin > IAM**, select **+ Grant access**, paste your Cloud Identity group or WIF `principalSet://` under **New principals**, assign the three minimal project-level roles (**BigQuery Job User** [`roles/bigquery.jobUser`], **MCP Tool User** [`roles/mcp.toolUser`], and **Service Usage Consumer** [`roles/serviceusage.serviceUsageConsumer`]), select **+ Add IAM condition** to set a temporary expiry timestamp (for example, seven days after the workshop), and select **Save**.
   * **Option B (Command line):** Run the time-bounded `gcloud projects add-iam-policy-binding ... --condition="expression=request.time < timestamp(...)"` commands provided in `starter_pack/setup_bigquery_demo.sql`.

The following Google Cloud Console **Grant access** drawer highlights **Add principals**, **Assign roles**, and **+ Add IAM condition** on your pilot project:

![Google Cloud Console IAM Grant access drawer for a pilot project showing New principals input, Select a role dropdown, Add IAM condition link, and Save button](images/42_gcp_iam_grant_condition.png)

4. **Grant dataset-level read access strictly on your target workshop dataset (never project-wide):** Restrict `roles/bigquery.dataViewer` strictly to your pilot dataset so attendees cannot read unrelated warehouse tables:
   * **Option A (Click-through BigQuery Studio — works for both Cloud Identity and WIF):** Open **BigQuery Studio**, select your workshop dataset, select **+ Share > Manage permissions**, select **+ Add principal**, enter your Cloud Identity group email or WIF `principalSet://` identifier, assign **BigQuery Data Viewer** (`roles/bigquery.dataViewer`), and select **Save**.
   * **Option B (Command line or SQL):** Run ``GRANT `roles/bigquery.dataViewer` ON SCHEMA `your_project.your_dataset` TO "group:workshop-users@example.com";`` for Cloud Identity groups, or run `bq update --source` for WIF `principalSet://...` principals (BigQuery SQL `GRANT` does not accept `principalSet://` identifiers).

The following BigQuery Studio **Share permissions** drawer shows **+ Add principal** and dataset-scoped role groups including **BigQuery Data Viewer**:

![Google Cloud Console BigQuery Studio Share permissions drawer showing Add principal button, Show inherited roles toggle, and BigQuery Data Viewer role group](images/43_gcp_bq_dataset_sharing.png)

5. **Stage the synthetic dataset and enforce a mandatory 50 GB/day per-user quota cap:** Run `starter_pack/setup_bigquery_demo.sql` strictly in a **dedicated, isolated pilot project** (never a shared production project running extract, transform, and load [ETL] or business intelligence [BI] service accounts). The script copies Google's public `bigquery-public-data.thelook_ecommerce` tables with 30-day table auto-expiration, `--location=US`, time-bounded IAM expiry conditions, commented-out Track A `GRANT` instructions, and full teardown commands. Then have an admin holding `roles/servicemanagement.quotaAdmin` cap BigQuery **Query usage per day per user** (`QueryUsagePerUserPerDay`) at 50 GB:
   * **Option A (Click-through Google Cloud Console):** Open **IAM & Admin > Quotas & System Limits**, type `Query usage per day per user` in the **Filter** bar, select **More actions (`⋮`) > Edit quota** on the **BigQuery API** row, set the new limit to `50` GB (51,200 MB), and submit.
   * **Option B (Command line):** Apply a consumer quota override via `gcloud alpha services quota update --service=bigquery.googleapis.com --consumer="projects/$BILLING_PROJECT_ID" --metric="bigquery.googleapis.com/quota/query/usage" --unit="1/d/{project}/{user}" --value=51200 --force`.

The following Google Cloud Console **Quotas & System Limits** screen shows the **BigQuery API** `Query usage per day per user` row filtered and ready for a 50 GB cap:

![Google Cloud Console IAM and Admin Quotas and System Limits table filtered to Query usage per day per user showing BigQuery API Quota Unlimited and Adjustable Yes](images/44_gcp_bq_quota_cap.png)

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on **BigQuery**, and complete your work account sign-in (Cloud Identity Google account, or WIF federated sign-in where configured for your tenant).
2. **Warm-up query:** Run a live natural-language warehouse question:
   `Using our connected BigQuery dataset, calculate the most recent full week's total orders, total revenue, average order value, and return rate compared to the prior week present in the dataset. Show the SQL you ran and format numbers per my Memory preferences.`
3. **Cross-source synthesis (high-impact Day 2 unlock):** Blend structured BigQuery data with an unstructured policy document in Drive or SharePoint:
   `Identify the top three product categories or segments exceeding our return or variance threshold in BigQuery over the most recent 30 days of data in the dataset, cross-reference them against our policy document and regional status notes in Drive or OneDrive, and build a one-page action plan with an interactive HTML chart.`
4. **Package as a reusable Skill:** Prompt Gemini to save this BigQuery-plus-Docs workflow as a reusable Skill so business leaders can re-run it weekly without writing SQL.

**Known watch-outs:**
* BigQuery returns `403 Permission Denied` or `SERVICE_DISABLED` if any of the three project-level IAM roles is missing on the billing project, if dataset-level `roles/bigquery.dataViewer` is missing on the target dataset, if `bigquery.googleapis.com` is not enabled on the customer billing project, or if the connector points to the GHP ID instead of the customer's billing project.
* **Departmental chargeback (`billing_project_id`) and push-down SQL:** Leaving `billing_project_id` blank resolves billing per user at runtime so each business unit pays its own BigQuery slots (requires per-BU `roles/bigquery.jobUser` plus `roles/bigquery.dataViewer` on data and `roles/mcp.toolUser` on hosted SaaS); a fixed central ID simplifies IAM at the cost of centralized billing. Always push `GROUP BY` and partition filters to SQL (staying well under the **10-minute [600s]** tool-call timeout), run an independent `COUNT(DISTINCT ...)` and `SUM(...)` control-total query, recalculate `openpyxl` formulas via `soffice --headless --convert-to xlsx` before reading cached values back, and append a four-part **Audit Appendix** (executed SQL, dataset/rows/nulls/freshness timestamp, Python calculation summary, and `PASS` or `RECONCILIATION FAILED` status).
* **VPC Service Controls (VPC-SC):** If your customer BigQuery project sits inside a VPC-SC perimeter, calls from the external GHP return `403 PERMISSION_DENIED` unless a VPC-SC ingress policy permits your pilot principals and agent identity to call `bigquery.googleapis.com` MCP methods (or run pilots in an isolated non-perimeter sandbox project containing **synthetic data only—never copy production data out of a VPC-SC perimeter**).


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

1. In Gemini Admin Console, enable the **Salesforce** connector pointing strictly to a **Salesforce Sandbox** instance for non-regulated pilots (enable the partner **Salesforce** plugin under **Plugins** only after InfoSec and Legal approve partner terms). In Salesforce, set Connected App **Permitted Users = `Admin approved users are pre-authorized`** scoped to your pilot profile or permission set, and verify sandbox **Login IP Ranges** allow Agent Gateway's dynamic cloud IPs—never relax production Salesforce Login IP Ranges for a pilot.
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

1. In Gemini Admin Console, enable **ServiceNow** targeting strictly a **sub-production or dev instance** for pilots.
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

1. In Gemini Admin Console, enable the **Slack** connector (approve the app in Slack **App Management** if workspace admin approval is required; keep the partner **Slack** plugin **Off** until InfoSec and Legal approve partner terms). Open **Manage access**, lock down **Organization** defaults to **`Block`** and **Access for new tools = `Block`**, and set channel-posting and message-sending tools strictly to **`Block`** for read-only pilots (or **`Ask`** only on isolated non-production test channels). **Slack Connect caution:** Instruct attendees never to query or post in externally shared **Slack Connect** channels during pilots.
2. Note the current GA boundary: the Slack connector reads and acts on Slack channels (respecting each user's private channel and direct message visibility) from Gemini on web and mobile; check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for updates on invoking Gemini directly inside Slack.

### End-user hands-on exercise (15 minutes)

1. Open **Customize > Connectors**, select **Connect** on **Slack**, and authorize your Slack workspace.
2. **Channel rollup prompt:**
   `Summarize the last seven days of decisions, unresolved questions, and owners across my key project Slack channels, compare them against our most recent project tracker document, and highlight any contradictions or unassigned action items.`

**Known watch-out:** Slack enforces a limit of two active OAuth tokens per user, workspace, and OAuth client; connecting the same user across a third separate Gemini instance invalidates older tokens.


## Module 6: Bring-your-own Custom MCP server (Preview)

**Best for:** Platform architects and engineering teams proving Gemini can reach internal APIs, proprietary databases, or Google Cloud remote MCP servers without moving data out of customer control.

### Admin setup (10 minutes, using Google Cloud Storage remote MCP)

Every Cloud Storage and OAuth setup step below pairs **Option A (Click-through Google Cloud Console)** with **Option B (Command line)**:

1. **Enable the Cloud Storage API and stage one synthetic pilot bucket** in a customer Google Cloud project (not the GHP; enabling `storage.googleapis.com` activates the managed remote Cloud Storage MCP endpoint automatically):
   * **Option A (Click-through Google Cloud Console):** Open **APIs & Services > Library**, search for **Cloud Storage API** (`storage.googleapis.com`), and select **Enable**. Then open **Cloud Storage > Buckets > + Create** to create a dedicated pilot bucket and upload one synthetic policy file (`customer_escalation_sla_policy.md` from `starter_pack/migration_samples/`).
   * **Option B (Command line):** Run `gcloud services enable storage.googleapis.com --project="$PILOT_PROJECT_ID"`, `gcloud storage buckets create "gs://$WORKSHOP_BUCKET" --project="$PILOT_PROJECT_ID" --location=US`, and `gcloud storage cp starter_pack/migration_samples/customer_escalation_sla_policy.md "gs://$WORKSHOP_BUCKET/"`.
2. **Grant workshop attendees least-privilege IAM roles** (never grant project-wide `roles/storage.admin` for read-only demos):
   * **Option A (Click-through Google Cloud Console):** Open **Cloud Storage > Buckets**, select your pilot bucket, open the **Permissions** tab, select **+ Grant access**, and assign **Storage Object Viewer** (`roles/storage.objectViewer`) strictly on `gs://<WORKSHOP_BUCKET>`. Then open **IAM & Admin > IAM > + Grant access** on the project to assign **MCP Tool User** (`roles/mcp.toolUser`) and **Service Usage Consumer** (`roles/serviceusage.serviceUsageConsumer`) with a time-bounded expiry condition (plus an optional custom role with strictly `storage.buckets.list` and `storage.buckets.get` only if attendees need to enumerate project buckets).
   * **Option B (Command line):** Run `gcloud storage buckets add-iam-policy-binding "gs://$WORKSHOP_BUCKET" --member="group:<email>" --role="roles/storage.objectViewer"` plus `gcloud projects add-iam-policy-binding` for `roles/mcp.toolUser` and `roles/serviceusage.serviceUsageConsumer`.
3. **Create an OAuth 2.0 Web Application client matching your identity model:**
   * **Google Workspace or Cloud Identity accounts (Click-through Google Cloud Console):** Open **Google Auth Platform > Clients > + Create client**, select **Application type: Web application**, enter a descriptive **Name**, add Authorized Redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`, optionally review **Use this client for an AI-powered agent**, and select **Create** (note: Google Auth Platform OAuth authenticates Google Accounts, not pure Entra ID or Okta WIF-only principals without Google accounts).
   * **Pure Microsoft Entra ID or Okta WIF shops (no Google accounts):** Use a custom MCP server hosted on Cloud Run or Google Kubernetes Engine (GKE) configured with an **Entra ID or Okta OAuth 2.0 App Registration** (redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`) that exchanges user tokens via Security Token Service (STS) and WIF—or test Google Cloud Storage remote MCP with a Cloud Identity pilot account.

The following Google Cloud Console **Google Auth Platform > Clients > Create OAuth client ID** screen shows the **Web application** type, **Authorized redirect URIs**, and the **Use this client for an AI-powered agent** option:

![Google Cloud Console Google Auth Platform Create OAuth client ID form showing Application type Web application, Authorized redirect URIs Add URI button, Use this client for an AI-powered agent checkbox, and Create button](images/45_gcp_auth_platform_oauth.png)

4. **Register and lock down the Custom MCP server in Gemini Admin Console:** Open **Library > Connectors**, select **+ Add MCP Server**, and register `https://storage.googleapis.com/storage/mcp` with **Authentication: OAuth 2.0** (never register internal servers with **None**), your vaulted OAuth Client ID and Secret (rotate or revoke pilot secrets after the workshop), **Enable PKCE Support** checked, **Use HTTP Basic Authentication** unchecked, read-only scope `https://www.googleapis.com/auth/devstorage.read_only`, Authorization URL `https://accounts.google.com/o/oauth2/v2/auth?access_type=offline&prompt=consent`, and Token URL `https://oauth2.googleapis.com/token`. Under **Skills (Optional)**, admins can attach up to five reviewed `.zip` Skills (up to 500 KiB each) telling Gemini how to shape arguments for the connector (apply IT prompt and code review before attaching connector-wide Skills). Under **Manage access**, enforce a strict **deny-by-default allowlist**: set **Organization** defaults to **`Set all tools = Block`** and **`Access for new tools = Block`**, then under **Groups > Workshop User Group** start from **`Set all tools = Block`** and **`Access for new tools = Block`** and explicitly allow only read tools (`read_object`, `list_objects`, and `get_object_metadata`) so all write and delete tools remain **`Block`**, then wait 10 minutes before testing:

![Gemini Admin Console Add MCP server modal showing Name, Server URL, None and OAuth 2.0 authentication options, and optional Skill archive upload](images/11_gac_add_mcp_server.png)

### End-user hands-on exercise (15 minutes)

1. Open **Customize > Connectors**, select **Connect** on your registered Custom MCP connector, and complete OAuth sign-in.
2. **Tool discovery and execution prompt:**
   `Use our connected Custom MCP server to read the sample policy file inside gs://<WORKSHOP_BUCKET> (replace with your pilot bucket name), and summarize the key rules alongside an action checklist.`

**Known watch-outs:**
* Custom MCP is in Preview (subject to Pre-GA terms). Cloud Storage remote MCP `read_object` enforces an 8 MiB per-object read limit, and the connector file-transfer cap is **13 MB** (stage datasets exceeding 50,000 rows as Parquet or CSV slices in `/workspace/stage/`).
* **Registry budgets, tool granularity, and write safety:** Treat **~100 Agent Registry resources per tenant and region** as a planning ceiling (skills, MCP servers, endpoints, agents, and bindings all count); design **three to eight coarse-grained operations per server** with at most **five admin skills (500 KB max)** per custom MCP connector. Annotate every write tool with `readOnlyHint=false` and `destructiveHint=true` paired with Gemini Admin Console **`Ask`** or **`Block`**, and pass a deterministic `idempotency_key` on retriable writes to prevent duplicate execution. In-sandbox child sub-agents inherit parent connector credentials regardless of local `allowed_tools` filters—enforce least privilege at the connector, Agent Gateway, or a separate Specialist A2A agent.
* **Model Armor payload ceiling (`<200 KiB` chunking):** Model Armor `inspect-and-block` handles roughly **256 KiB payload / 320 KiB envelope**; never return multi-MB payloads inline via MCP—save large files to `/workspace/` via paginated summaries or short-lived signed HTTPS URLs and chunk text below **200 KiB** before passing to the model.
* If the first Cloud Storage MCP call returns a transient token-delegation error immediately after connecting, start a new task and retry.
* **VPC-SC, inbound hardening, and static egress:** If your pilot project uses VPC Service Controls, configure a VPC-SC ingress policy for `storage.googleapis.com` MCP calls (or use a non-perimeter sandbox project containing **synthetic data only—never copy production data out of a VPC-SC perimeter**). Gemini does not yet offer a static outbound IP for Agent Gateway (check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for `PSC-I` status); for custom MCP servers hosted on Cloud Run or GKE, enforce inbound OAuth 2.0 or OpenID Connect (OIDC) JSON Web Token (JWT) validation (verifying `iss`, `aud`, `exp`, and scopes), front endpoints with Cloud Armor Web Application Firewall (WAF) rules, apply strict outbound anti-server-side request forgery (SSRF) allowlists (blocking loopback, `169.254.169.254`, and unauthorized RFC-1918 ranges), and route egress to private downstream APIs via Direct Virtual Private Cloud (VPC) Egress and Cloud Network Address Translation (NAT), Cloud Virtual Private Network (VPN), or Cloud Interconnect.


## Module 7: Snowflake-managed MCP server and Retail ERP systems

**Best for:** Retail, consumer packaged goods (CPG), merchandising, supply chain, and finance teams whose core operational tables live in **Snowflake**, **Oracle NetSuite**, **Shopify**, **SAP S/4HANA**, or **Workday**.

As of December 15, 2026, Gemini Admin Console includes built-in connectors for **Oracle NetSuite (GA, 30 actions)** and **Shopify (Preview, 37 actions)** alongside **Looker** and **Knowledge Catalog (Preview, 16 actions)**, while **Snowflake** connects cleanly without data replication through a **Snowflake-managed MCP server** registered under Gemini Admin Console **+ Add MCP Server (Custom MCP Preview)**.

### Admin setup (10 minutes, using Snowflake-managed MCP)

Pair **Option A (Click-through Snowsight and Gemini Admin Console)** with **Option B (Snowflake SQL CLI)** to expose strictly read-only curated views over OAuth 2.0 with PKCE:

1. **Create a read-only Snowflake-managed MCP server and OAuth 2.0 security integration** in a dedicated non-production Snowflake database and schema (never bind write-enabled SQL tools to a Day 2 pilot):
   * **Option A (Click-through Snowsight):** Sign in to **Snowsight** as a Snowflake administrator, open **Projects > Worksheets > + SQL Worksheet**, select your pilot role, warehouse, database, and schema in the worksheet header, and run the two read-only DDL statements below. Confirm the new MCP server and OAuth integration appear under **Data > Databases** and **Admin > Security**.
   * **Option B (Snowflake SQL CLI — `snow sql` or Snowsight SQL):**

```sql
-- 1. Create a Snowflake OAuth 2.0 + PKCE security integration for Gemini Agent Gateway
CREATE OR REPLACE SECURITY INTEGRATION gemini_mcp_oauth
  TYPE = OAUTH
  OAUTH_CLIENT = CUSTOM
  ENABLED = TRUE
  OAUTH_CLIENT_TYPE = 'CONFIDENTIAL'
  OAUTH_REDIRECT_URI = 'https://vertexaisearch.cloud.google.com/oauth-redirect'
  OAUTH_ENFORCE_PKCE = TRUE
  OAUTH_ALLOW_NON_TLS_REDIRECT_URI = FALSE
  OAUTH_ISSUE_REFRESH_TOKENS = TRUE
  OAUTH_REFRESH_TOKEN_VALIDITY = 86400;

-- Retrieve Client ID and Client Secret (vault securely; rotate after pilot)
SELECT SYSTEM$SHOW_OAUTH_CLIENT_SECRETS('GEMINI_MCP_OAUTH');

-- 2. Create a read-only Snowflake-managed MCP server scoped to curated pilot views
CREATE OR REPLACE MCP SERVER pilot_db.retail_analytics.merchandising_mcp
  FROM SPECIFICATION $$
    tools:
      - name: "run-readonly-sql"
        type: "SYSTEM_EXECUTE_SQL"
        description: "Run read-only analytical SQL queries against approved pilot retail views."
        read_only: true
  $$;

-- 3. Grant least-privilege Snowflake RBAC strictly to your pilot role
GRANT USAGE ON DATABASE pilot_db TO ROLE gemini_pilot_reader;
GRANT USAGE ON SCHEMA pilot_db.retail_analytics TO ROLE gemini_pilot_reader;
GRANT USAGE ON WAREHOUSE pilot_xs_wh TO ROLE gemini_pilot_reader;
GRANT SELECT ON ALL VIEWS IN SCHEMA pilot_db.retail_analytics TO ROLE gemini_pilot_reader;
GRANT USAGE ON MCP SERVER pilot_db.retail_analytics.merchandising_mcp TO ROLE gemini_pilot_reader;
```

2. **Register and lock down the Snowflake MCP server in Gemini Admin Console (Click-through):**
   * Open [Gemini Admin Console](https://gemini.admin.google.com) under **Library > Connectors** and select **+ Add MCP Server**.
   * Enter **Server URL** using hyphens (never underscores) in your Snowflake account hostname: `https://<account-url>/api/v2/databases/<database>/schemas/<schema>/mcp-servers/<server_name>`.
   * Select **Authentication: OAuth 2.0**, enter the vaulted **Client ID** and **Client Secret**, check **Enable PKCE Support**, uncheck **Use HTTP Basic Authentication**, enter your Snowflake Authorization URL (`https://<account-url>/oauth/authorize`), Token URL (`https://<account-url>/oauth/token-request`), and least-privilege role scope (`session:role:GEMINI_PILOT_READER`), and save.
   * Open **Manage access**, enforce **`Organization: Set all tools = Block`** and **`Access for new tools = Block`** first, then under **Groups > Workshop User Group** explicitly allow only `run-readonly-sql` (keeping `Access for new tools = Block`), and wait 10 minutes before testing.

### End-user hands-on exercise (20 minutes)

1. Open **Customize > Connectors**, select **Connect** on your registered **Snowflake Merchandising MCP** connector, and complete per-user Snowflake OAuth sign-in.
2. **Cross-cloud retail synthesis prompt:**
   `Query our connected Snowflake pilot views for the top five product categories with the highest week-over-week margin erosion or stockout rate, cross-reference those findings against our merchandising and vendor SLA policy in Drive or OneDrive, and build an executive briefing table with a one-page interactive HTML summary dashboard.`
3. **Save as a reusable Skill:** Prompt Gemini to package this Snowflake-plus-Policy check as a reusable Skill so category managers can re-run it weekly without writing SQL.

### Retail and ERP companion patterns (NetSuite, Shopify, SAP, and Workday)

Use the following reference table when extending Day 2A beyond Snowflake into commercial retail or enterprise resource planning (ERP) systems:

| Enterprise system | Integration pattern | Recommended pilot governance |
| :--- | :--- | :--- |
| **Oracle NetSuite** | Built-in **Oracle NetSuite** connector (**GA**, 30 actions) in Gemini Admin Console **Library > Connectors** | Target a NetSuite Sandbox account, set **Organization = Block** and **Access for new tools = Block**, allow read tools (`Search`, `Get`), gate record updates with **`Ask`**, and block deletes |
| **Shopify** | Built-in **Shopify** connector (**Preview**, 37 actions) in Gemini Admin Console **Library > Connectors** | Target a Shopify development or staging store, enforce deny-by-default tool scoping, and keep order-fulfillment, refund, and inventory-mutation actions set to **`Block`** during initial pilots |
| **SAP S/4HANA** | **Custom MCP (Preview)** wrapper on Cloud Run calling SAP OData APIs (or SAP Integration Suite) via per-user OAuth 2.0 + PKCE | Validate inbound JWTs, enforce SAP user-level authorization checks, expose strictly read-only order and inventory tools first, and route private egress via Direct VPC Egress and Cloud VPN or Interconnect |
| **Workday** | **Custom MCP (Preview)** wrapper on Cloud Run calling Workday REST or RaaS APIs via Workday API Client (**Authorization Code** grant + PKCE) | Restrict initial scopes strictly to non-sensitive directory, time-off, or learning endpoints; keep compensation and payroll data out of Global pilots until regional residency and compliance milestones are available |

**Known watch-outs:**
* Snowflake OAuth rejects underscores in account hostnames during TLS and redirect validation—always use hyphenated Snowflake account URLs (`orgname-accountname.snowflakecomputing.com`).
* Snowflake network policies that restrict sign-in strictly to corporate IP ranges block Agent Gateway's dynamic egress IPs; test inside an isolated non-production Snowflake pilot account rather than loosening production Snowflake network policies.
* Custom MCP is in Preview (subject to Pre-GA terms); wait 10 minutes after saving or modifying a Custom MCP registration before testing.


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
3. Review or update calculation logic in `scripts/compute_variance.py`, re-zip the folder, and distribute it to teammates using **Customize > Skills > + Add skill > Upload** (or update an existing Skill in place via **More options (`...`) > Replace skill**). For branded deliverables, keep Skill ZIPs **under 50 KB** (`SKILL.md`, script, and `references/brand_tokens.json`), fetch heavy `.pptx` base decks at runtime (avoid `.potx`, which fails in `python-pptx`), run `soffice --headless --convert-to xlsx` to populate cached formula values, convert slides to PNG via `pdftoppm` for overlap QA, and keep Canvas HTML 100% self-contained.

### Classify automation patterns and run a five-stage verifier for regulated workflows

Classify enterprise automations into roughly **60% plain team skills** (briefings, drafting, digests), **20% deterministic workflow skills** (`SKILL.md`, `references/`, and Python state machine), and **20% standalone Specialist A2A agents** (high-risk writes, independent identity, or SLA boundaries; check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) for native A2A connector status). For regulated multi-step reviews where unchecked chains compound errors, run five deterministic stages in Python:

1. **Ingest and scope lock:** Download large files to `/workspace/`, SHA-256 hash inputs, record `run_id` and `playbook_version` in `/workspace/state.json`, and chunk text below **200 KiB**.
2. **Bounded extraction:** Extract fields to strict JSON (`status`: `FOUND` or `ABSENT_IN_DOCUMENT`, value, non-empty verbatim `quote`, `page_ref`), retrying only missing or malformed entries.
3. **Rule scoring:** Score extracted items against `references/playbook_rules.json` (`PASS`, `DEVIATION_MINOR`, `BLOCKER_ESCALATE`).
4. **Verbatim citation verifier:** Normalize whitespace, smart quotes, and hyphenated PDF breaks; confirm every extracted quote exists verbatim in the raw source document (escalating missing citations to a blocker); halt any mismatch for human review before marking verification complete.
5. **Review pack, archival, and approval:** Require verification completion before assembling the output pack, HTML-escape rendered fields, archive run state and outputs beyond the **63-day** platform trajectory window to Drive, SharePoint, Cloud Storage, or BigQuery, and gate writes behind Gemini Admin Console **`Ask`** policies.

### Verify the zero-trust security boundary for CISO and IT reviews

The following architectural controls separate untrusted code execution from enterprise credentials and high-consequence actions:

* **Ephemeral, zero-credential gVisor-sandboxed environment:** Every task executes inside a disposable gVisor isolated security container that holds zero user OAuth tokens, API keys, or service-account secrets.
* **Cryptographic agent identity and policy-enforced gateway:** Each agent receives a unique Secure Production Identity Framework for Everyone (SPIFFE) workload identity, and all external tool calls route through **Agent Gateway**, which injects user-scoped credentials only after checking administrator allowlists and **Model Armor** prompt-injection screening. Disabled connectors are blocked by default; for enabled third-party connectors, administrators must explicitly switch **Organization** defaults, **Access for new tools**, and sensitive write tools from `Allow` to `Ask` or `Block`.
* **Gateway-enforced versus prompt-level approval controls:** When a connector write tool is set to **`Ask`** in Gemini Admin Console, the approval card executes outside the untrusted sandbox so generated code cannot trigger, forge, or bypass a human approval decision. Review three approval-control distinctions during security assessments:
  1. Users can select sticky **`Always allow`** on an **`Ask`** prompt (bypassing future prompts for that tool); therefore, always set truly irreversible or privileged tools (such as Entra directory writes, `Outlook Send Mail`, `Delete`, `Cancel Job`, and `delete_bucket`) to **`Block`**.
  2. **`Allow if safe`** executes actions classified as low-risk automatically without pausing.
  3. A Skill's Phase 2 chat pause is prompt-guided unless backed by a connector-level **`Ask`** policy in Gemini Admin Console. Cloud Audit Logs record governed tool calls with caller, agent, and owner attribution in the GHP (confirm GHP Security Information and Event Management [SIEM] audit-log export setup with your Google onboarding engineer).
