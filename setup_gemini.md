# Gemini Day 1 value workshop: admin setup and prerequisites

**Audience:** Customer IT administrators, Cloud Identity or Microsoft Entra ID administrators, and Cloud Billing administrators
**Timing:** Complete three to five business days before the Day 1 workshop (allow 10 business days for Microsoft 365 Entra ID app review and Conditional Access)
**Track-specific connector guides:** After finishing the shared steps below, complete only your track's setup guide:
* [Admin setup: Track A (Google Workspace)](setup_gemini_track_a_workspace.md)
* [Admin setup: Track B (Microsoft 365)](setup_gemini_track_b_m365.md)
**Printable sign-off sheet:** Hand the one-page [IT administrator Day-0 readiness checklist (PDF)](starter_pack/admin_readiness_checklist.pdf) ([Markdown](starter_pack/admin_readiness_checklist.md)) to Identity, Billing, and Security owners for sign-off
**Product documentation:** See the [Administrator guide overview](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin) and [Security and governance in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/security).
**Last updated:** December 29, 2026

## Prepare your environment for Day 1 value

Gemini runs as a Google-managed software-as-a-service (SaaS) instance bound one-to-one to your organization's Customer ID, rather than an indexed project inside your own Google Cloud organization. Completing these shared administrator steps before the workshop helps every attendee sign in cleanly and work against approved pilot data from the first minute.

Unlike earlier deployments that relied on batch-indexed Cloud Storage data stores, Gemini connects live to your enterprise systems through governed Model Context Protocol (MCP) and OAuth connectors. Every task runs inside an ephemeral, zero-credential cloud sandbox behind Agent Gateway, and administrators configure access once in [Gemini Admin Console](https://gemini.admin.google.com).

The following architecture diagram illustrates how Model Armor, the isolated zero-credential task environment, Agent Gateway, and human approval prompts protect every user task:

![Gemini task protection architecture showing prompts screened by Model Armor entering an isolated zero-credential task environment, routing through Agent Gateway for policy enforcement and token injection before reaching enterprise apps, with human-in-the-loop approvals for sensitive actions](images/01_task_protection_architecture.png)

## Confirm prerequisites before setup

Confirm every item in the following checklist before running the configuration steps:

| Requirement | Owner | Verified state required for workshop |
| :--- | :--- | :--- |
| Tenant allowlisting and provisioning | Google onboarding team and Customer IT admin | Dedicated Google-Hosted Project (GHP) provisioned on Global data residency with two to three Google-account admins on a live provisioning call; Customer ID and identity model (Cloud Identity SSO versus pure BYOID) bound permanently; confirm no conflicting active Workspace EAP on the same Customer ID and **never delete a production instance** |
| Cloud Identity Admin Security Group | Workspace or Cloud Identity admin | One flat Google Group with the **Security** label enabled and zero nested non-security groups ([turn on the Security label](https://support.google.com/a/answer/10607394)) |
| Workshop User Group | Identity admin | One Google Group (Cloud Identity) or Workforce Identity Federation (WIF) group principal containing all workshop attendees |
| Cloud Billing account and licenses | Cloud Billing admin and GHP Admin | Active Cloud Billing account linked to the GHP with assigned Enterprise, Enterprise Plus, or Pay-as-you-go seats |
| Identity provider readiness | Identity admin | Cloud Identity Google accounts active, or Workforce Identity Federation (WIF) pool and provider (Microsoft Entra ID or Okta) configured with your Google onboarding team; **note:** WIF tenants still use a no-cost Cloud Identity Free Customer ID and Admin Security Group to administer Gemini Admin Console |
| Web browser and network allowlist | Customer IT admin | Attendees have access to Gemini on web in a dedicated Chrome or Microsoft Edge for Business work profile; pair URL allowlisting with browser **Tenant Restrictions** (`RestrictSigninToPattern`, `X-GoogApps-Allowed-Domains`, or Entra Tenant Restrictions v2); configure proxies as **Direct / Do Not Isolate** with WebSockets enabled; minimum FQDN baseline includes `enterprise.gemini.google.com`, `enterprise.gemini.cloud.google` (WIF), `vertexaisearch.cloud.google.com`, `accounts.google.com`, `fonts.googleapis.com`, and `fonts.gstatic.com` (plus `gemini.admin.google.com`, `auth.cloud.google`, `login.microsoftonline.com`, `docs.cloud.google.com`, `*.googleapis.com`, `*.gstatic.com`, `*.googleusercontent.com`, your WIF IdP domain, and `admin.google.com`, `console.cloud.google.com`, and `shell.cloud.google.com` for admins) |

### Confirm Day 1 data boundary

Day 1 runs on **Global** data residency using non-regulated or synthetic data (`starter_pack/`). Keep these two points in mind before binding a Customer ID:

* **Permanent Customer ID binding:** Your Customer ID binds permanently one-to-one to the Global GHP (and switching between Cloud Identity SSO and pure BYOID breaks continuity). Check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes) before binding a primary production Customer ID, or use a non-production Customer ID for workshops if regional residency or regulated compliance attestations are required.
* **Data privacy and feedback:** Google does not use Customer Data to train Google's foundation models without your permission. Do not attach confidential or regulated data to in-product **Send feedback** reports. **Note:** For Crawl-pilot compliance, Org Policies, 63-day audit archival, and third-party model governance, see **Post-workshop pilot and rollout governance** in [Facilitator and support kit](facilitator_and_enablement_kit.md).

### Run a one-minute Security Group check

Delegated Gemini Administrator assignment fails if your admin group lacks the Cloud Identity **Security** label or nests a standard group inside it. Keep your onboarding details ready (Customer ID `Cxxxxxxxx`, Admin Security Group email, Cloud Billing Account ID, and WIF pool or provider IDs if using Bring Your Own Identity [BYOID]) and complete this verification in [Google Admin Console](https://admin.google.com):

1. Open **Directory > Groups** and select your designated Gemini Admin group.
2. Confirm the **Security** badge displays next to the group name. If it is missing, select **Group information > Labels** and enable **Security**.
3. Open **Members** and confirm the group is flat (direct admin users only, with zero nested non-security groups).

## Step 1: Link billing and assign workshop licenses

If your organization already holds Gemini Enterprise seats on an existing Google Cloud project, move unassigned seats to your new GHP. See [Manage billing and payments](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/manage-billing) and [Manage users, groups, and licenses](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/assign-licenses) for product documentation. The administrator running this step must hold **Billing Account Administrator** (`roles/billing.admin`) or **Billing Account User** (`roles/billing.user`) on the target Cloud Billing account, belong to the **Cloud Identity Admin Security Group** (which holds `roles/billing.projectManager` on the GHP to link billing), hold `roles/serviceusage.serviceUsageAdmin` and `roles/serviceusage.serviceUsageConsumer` on a dedicated admin or quota project (`QUOTA_PROJECT_ID`), and hold `roles/discoveryengine.admin` on any legacy project when unassigning active users.

Follow these steps to link billing and provision attendee seats (complete license moves at least two business days before the workshop because subscription seat retraction is limited to once per Pacific calendar day). The initial Google-Hosted Project (GHP) billing link below requires a command-line call because GHPs sit outside your Cloud Organization's Console project picker until linked:

1. **Enable Cloud Billing API and link your billing account to the GHP:**
   * **Option A (Click-through Google Cloud Console — enable API and verify after linking):** In Google Cloud Console inside a dedicated admin or quota project you manage (never a shared production application project), open **APIs & Services > Library**, search for **Cloud Billing API** (`cloudbilling.googleapis.com`), and select **Enable**. Run the one-time Cloud Shell command in Option B to attach billing, then complete Steps 3 to 8 in Google Cloud Console and Gemini Admin Console.
   * **Option B (Command line — Google Cloud Shell):** Open Google Cloud Shell in your dedicated admin or quota project, enable the Cloud Billing API, and link your billing account to the GHP ID shared during onboarding (`project-xxxxxxxxxxxxx`). The command below passes the short-lived bearer token via a process-substituted curl config so the token never appears in process command-line arguments:

```bash
set -euo pipefail
BA_ID="XXXXXX-XXXXXX-XXXXXX"             # Billing Account ID
BA_ID="${BA_ID#billingAccounts/}"        # Safely strip any accidental prefix
GHP_PROJECT_ID="project-xxxxxxxxxxxxx"   # Exact GHP ID from onboarding
QUOTA_PROJECT_ID="$(gcloud config get-value project 2>/dev/null || true)"
[[ -n "$QUOTA_PROJECT_ID" ]] || { echo "Run: gcloud config set project YOUR_ADMIN_PROJECT_ID" >&2; exit 1; }
gcloud services enable cloudbilling.googleapis.com --project="$QUOTA_PROJECT_ID"
curl -sS --fail-with-body -X PUT \
  -K <(printf 'header = "Authorization: Bearer %s"\n' "$(gcloud auth print-access-token)") \
  -H "x-goog-user-project: $QUOTA_PROJECT_ID" \
  -H "Content-Type: application/json" \
  "https://cloudbilling.googleapis.com/v1/projects/${GHP_PROJECT_ID}/billingInfo" \
  -d "{\"billingAccountName\": \"billingAccounts/${BA_ID}\"}"
echo
gcloud billing projects describe "$GHP_PROJECT_ID" --billing-project="$QUOTA_PROJECT_ID"
```

2. Confirm the final output displays `billingEnabled: true` (or confirm the linked billing account under Google Cloud Console **Billing > Account management**).
3. In Google Cloud Console, open **Gemini Enterprise > Plans and billing**, verify your selected billing account, and select your active subscription:

![Google Cloud Console Gemini Enterprise Plans and billing screen showing the selected billing account dropdown, Plans and billing navigation entry, and an active Gemini Enterprise subscription row](images/03_cloud_console_plans_billing.png)

4. Select **Distribute Licenses**, unassign active users on any legacy project first if retracting seats, retract from any legacy regional (`us` or `eu`) distribution as needed, select **Add license distribution**, choose **global (Global)** as the region, enter your GHP ID and workshop seat count, and select **Submit**:

![Google Cloud Console Distribute Licenses drawer showing global region selection, per-project license counts, Add license distribution button, and Submit button](images/04_cloud_console_distribute_licenses.png)

5. Open [Gemini Admin Console](https://gemini.admin.google.com) and move between sections using the main navigation menu (**Home**, **Configurations**, **Library**, **Directory**, **Usage & spend**, **Billing**, and **Analytics**) rather than typing guessed URL subpaths such as `/home` or `/library`, which return HTTP 404. If you encounter an HTTP 404 error as an admin on the root URL, sign in to [Google Admin Console](https://admin.google.com) first in the same browser session, open **Generative AI > Gemini Enterprise**, and reopen Gemini Admin Console:

![Google Admin Console main navigation menu highlighting Generative AI and the Gemini Enterprise entry](images/02_wac_generative_ai_nav.png)

6. In Gemini Admin Console, open **Directory** ([Gemini Admin Console Directory](https://gemini.admin.google.com/directory?active_tab=users)) to review active subscriptions and explicitly assign licenses to your Cloud Identity workshop attendees via **+ Assign license** (for pure WIF tenants, see [Admin setup: Track B (Microsoft 365)](setup_gemini_track_b_m365.md)):

![Gemini Admin Console Directory page showing active Subscriptions summary, Auto-assign control, Organization Users and Groups tabs, and the Assign license button](images/05_gac_directory_subscriptions_users.png)

7. **Keep Auto-assign OFF for bounded workshops:** Because **Auto-assign licenses** grants a license to any Cloud Identity user who signs in (without group filtering—even on hybrid WIF tenants where Cloud Identity accounts exist outside Entra App #1), keep it **Off** during the workshop so only approved attendees receive seats. Enable **Auto-assign** only for broad org-wide rollouts:

![Gemini Admin Console Auto-assign licenses modal showing the Auto-assign toggle enabled, subscription selector dropdown, and Save button](images/06_gac_directory_auto_assign.png)

8. Open **Billing** in the Gemini Admin Console navigation menu to confirm your active subscription quantity and monthly Cloud Billing linkage:

![Gemini Admin Console Billing page confirming active Gemini Enterprise subscription seat quantity and Google Cloud monthly invoice billing notice](images/07_gac_billing_verification.png)

## Step 2: Configure core governance and model settings

Configure feature controls, spend limits, and optional models once in Gemini Admin Console so workshop attendees can complete every exercise without hitting disabled toggles or surprise overages.

Verify the following settings in [Gemini Admin Console](https://gemini.admin.google.com) under **Configurations**:

![Gemini Admin Console Configurations General view showing Memory, Skills, Plugins, Default access for connectors, Web search and browsing, Google models, and Third-party and partner models controls](images/23_gac_configurations_general.png)

* **Feature controls (least-privilege defaults):** See [Configure settings](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/configure-settings) and [Manage plugins](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/manage-plugins). Verify **Memory**, **Skills**, and **Connectors** are toggled **On**. Note that **Default access for connectors** under **Configurations > General** provides global binary access (**Allow connector access** or **Don't allow connector access**); granular **Allow**, **Allow if safe**, **Ask**, and **Block** tool policies are configured per connector inside **Library > Connectors > Manage access**. Keep **Enable skill security scanning** **On** (this causes the 25 to 30 second spinner when users select **Save skill**). Keep **Plugins** toggled **Off** by default until InfoSec and Legal approve partner terms for specific plugins. Enable **Web search and browsing** only for cohorts that require it—web search sends query terms outside your tenant perimeter under Google Search grounding terms, and pairing outbound browsing with live enterprise connectors widens indirect prompt-injection exposure.
* **Skill governance (`Library > Skills`):** See [Manage and govern skills](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/govern-skills). Google's automated upload scan checks archive integrity and known malware. Have IT inspect the `starter_pack/` `.zip` archives before sharing, prohibit untrusted external `.zip` uploads, and keep org-wide skill sharing **Off**. **Note:** See **Post-workshop pilot and rollout governance** in [Facilitator and support kit](facilitator_and_enablement_kit.md) for ongoing Skills Catalog lifecycle operations.
* **Human approval gates and live-chat verification:** Prefer explicit **`Allow`**, **`Ask`**, and **`Block`** policies over **`Allow if safe`** so tool behavior is deterministic and easy to verify. Keep **`Ask`** policies active on approved draft and document-create actions so attendees test real approval cards during the workshop. Block Drive external sharing, permission, and delete tools for Track A workshops (keeping approved draft-create tools set to **`Ask`** so Labs 0, 2, and 5 work). Always test **Connect**, **Disconnect**, **`Ask`** cards, and **Disabled** actions live in chat rather than relying solely on console toggle states. Because users can select sticky **`Always allow`** on an `Ask` card, always set truly irreversible or privileged tools to **`Block`**.
* **Spend guardrails and pooled quotas:** One license seat cannot be dual-used concurrently on legacy customer-project Gemini Enterprise and Gemini Agent. First-party Google models (including **Auto** routing) draw from your plan's shared pooled quota; check official rates in [Quotas and overages for plans](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/quotas-and-overages), [Manage usage, quotas, and spend caps](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/quotas), and [How billing works](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/how-billing-works). Keep **Pay-as-you-go usage above quota** set to **Off** for the workshop.
* **Third-party and partner models (default off):** See [Models in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/models). Keep **Third-party and partner models** toggled **Off** for Day 1 (all Day 1 labs run on default Google models under pooled quota). Before enabling partner models or overage spend caps after the workshop, review **Post-workshop pilot and rollout governance** in [Facilitator and support kit](facilitator_and_enablement_kit.md).

## Step 3: Enable your base productivity suite connector

Every workshop runs on one of two base productivity tracks. See [Connectors in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/connectors) for connector documentation, and open only the guide matching your organization's suite:

* **Google Workspace (Gmail, Calendar, Drive, Docs, Sheets, Slides, and Chat):** [Admin setup: Track A (Google Workspace)](setup_gemini_track_a_workspace.md)
* **Microsoft 365 (Outlook, Calendar, OneDrive, SharePoint Online, Teams, and Entra ID):** [Admin setup: Track B (Microsoft 365)](setup_gemini_track_b_m365.md)

The following Gemini Admin Console screen shows the **Library > Connectors** catalog where administrators enable connectors, select **Manage access**, or add custom MCP servers:

![Gemini Admin Console Library Connectors view showing the Connectors, Agents, and Skills tabs, connector rows with Manage access buttons, and the Add MCP Server button](images/09_gac_library_connectors.png)

**Optional Day 2 clinics:** Day 2 enterprise connectors and platform migrations are outside Day 1 setup. When planning a Day 2 clinic after the workshop, review [Day 2: Scale and migrate](day2_overview.md) and [Day 2A: Enterprise connectors](day2_enterprise_connectors.md).

## Step 4: Prepare optional synthetic sandbox data

Attendees gain the highest Day 1 value working on their own non-sensitive inbox, calendar, and project files. Have IT and AppSec inspect every archive inside `starter_pack/` (check `SKILL.md` and `scripts/` inside each `.zip` file) before distributing the folder:

* **Lab 0 workspace seeder (`workshop-seed-data.zip`):** Connected Track A or Track B attendees on empty test accounts upload this archive under **Customize > Skills > + Add skill > Upload** (do not unzip it; allow roughly 15 seconds for the automated safety scan), select **Use now**, and populate four realistic synthetic documents inside a **Gemini Workshop Sandbox** folder in three to four minutes.
* **Lab 5 sample spreadsheet (`variance_sample.xlsx` and `variance_sample.csv`) and department workbooks (`role_workbooks/`):** A five-row synthetic regional sales revenue workbook plus five downloadable department `.xlsx` workbooks matching `starter_pack/role_prompt_pack.md`.
* **Lab 6 and Notebook sample PDFs (`q4_operational_priorities_plan.pdf`, `customer_escalation_sla_policy.pdf`, and `sample_rfp_cymbal_retail.pdf`):** Three single-page synthetic business documents for Lab 6 Projects and the **Gemini Notebook** closeout sprint.
* **Backup Skills (`backup_skills/exec-meeting-prep.zip` and `backup_skills/variance-action-check.zip`):** Pre-built safety-net Skill archives for facilitators if an attendee falls behind in Lab 3 or Lab 5.
* **Upload-blocked paste pack (`starter_pack/fallback_paste_pack.md`):** Facilitator backup text pack (also nested under **Facilitator and support kit** in the workshop kit Doc) distributed via meeting chat when corporate DLP blocks local file uploads.
* **Optional BigQuery demo setup (`setup_bigquery_demo.sql`) and Day 2 migration samples (`migration_samples/`):** Synthetic assets for optional Day 2 clinics.

## Step 5: Run a five-minute Day-0 smoke test

Complete this verification as one non-admin test attendee at least 24 hours before the workshop:

1. Copy the exact end-user sign-in link from [Gemini Admin Console](https://gemini.admin.google.com) **Home** using the **Copy link** button (see [Share your organization's sign-in URL](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/sign-in-url) and [Get support](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/get-support)):
   * **Cloud Identity sign-in link:** `https://enterprise.gemini.google.com/cid/<CONFIG_ID>`
   * **BYOID (WIF) sign-in link:** `https://auth.cloud.google/signin/locations/global/workforcePools/<POOL_ID>/providers/<PROVIDER_ID>?continueUrl=https://enterprise.gemini.cloud.google/cid/<CONFIG_ID>`
   * **Important:** Never distribute bare `https://enterprise.gemini.google.com` or bare `https://enterprise.gemini.cloud.google` without the `/cid/<CONFIG_ID>` path—bare root URLs return HTTP 404 for Enterprise tenants.

The following Gemini Admin Console **Home** screenshot highlights the tenant sign-in link card and **Copy link** button alongside the main navigation menu:

![Gemini Admin Console Home page showing the tenant sign-in URL card with the Copy link button, setup checklist actions, and main navigation menu](images/27_gac_home_signin_link.png)

2. Open a clean Chrome or Edge for Business work profile (or an Incognito window if testing alongside another account) and sign in as the test attendee.
3. In the main navigation menu, select **Customize > Connectors** and verify that the base suite (Google Workspace apps or Microsoft 365) connects without permission errors.
4. Run three positive smoke checks and two negative governance checks:
   * **Positive check 1 (Read grounding):** `What meetings are on my calendar this week, and what are my three most recent files?`
   * **Positive check 2 (Approval gate):** `Create a short draft outline for a quarterly kickoff in a new document, and do not share it.`
   * **Positive check 3 (Notebook, when enabled):** Open **Gemini Notebook** in the main navigation menu (check under **1 more** or **Customize navigation** if collapsed) and confirm `+ New notebook` loads cleanly. If **Gemini Notebook** is absent from your tenant, skip the closeout sprint during the workshop and proceed directly to Lab 7 cleanup.
   * **Negative check 1 (Blocked irreversible action):** Prompt the test user to send a test email to an internal address and confirm Agent Gateway denies the blocked send action rather than sending or prompting to send. Also confirm disabled workshop write tools (Drive sharing, permission, and delete tools on Track A, and CLI writes) remain blocked live in chat.
   * **Negative check 2 (Bounded pilot access):** Sign in with one **unassigned non-pilot** user account and confirm the user is denied access and does not receive an auto-assigned license.

   **Note:** Moving into a Crawl pilot with unattended Monday-morning briefings on Track B or BYOID? Run the 48-to-72-hour weekend auth check in **Post-workshop pilot and rollout governance** of [Facilitator and support kit](facilitator_and_enablement_kit.md) before pilot exit.
5. Share the verified sign-in link with attendees in the calendar invite.

## Troubleshoot common pre-workshop issues

Use the following reference table to resolve setup errors before the session starts:

| Symptom or error | Likely cause | Resolution |
| :--- | :--- | :--- |
| HTTP 404 after attendee signs in | Attendee opened bare `enterprise.gemini.google.com` or `enterprise.gemini.cloud.google`, lacks a license, or lacks group access (or WIF Entra >150-group claim overage) | Share the full `/cid/<CONFIG_ID>` or WIF URL, confirm license assignment, verify group membership, and scope Entra App #1 group claims to **Groups assigned to the application** |
| "Couldn't load workspace configuration" or "Couldn't load projects" after sign-in | Seats were purchased on the Cloud Billing account, but zero seats were distributed to the Global region on the GHP | Open Google Cloud Console **Gemini Enterprise > Plans and billing > Distribute Licenses**, add a **global (Global)** seat distribution to your GHP ID, select **Submit**, and have the attendee refresh |
| HTTP 404 when admin opens `gemini.admin.google.com` or a subpath | Admin session is not authenticated to Google Admin Console first, or a non-existent subpath such as `/home` or `/library` was typed directly | Sign in to [Google Admin Console](https://admin.google.com) in the same browser window, open root [Gemini Admin Console](https://gemini.admin.google.com), and move between pages using the main navigation menu |
| Billing link API returns HTTP 403 or 400 | Admin lacks `roles/billing.projectManager` on the GHP, `cloudbilling.googleapis.com` is disabled, empty `$QUOTA_PROJECT_ID`, or duplicated `billingAccounts/` prefix | Set `gcloud config set project`, confirm admin is in GHP Admin Security Group, enable `cloudbilling.googleapis.com`, strip any `billingAccounts/` prefix, and check the once-per-Pacific-day seat retraction limit |
| Corporate browser data loss prevention (DLP) blocks local `.zip`, `.xlsx`, or `.pdf` uploads | Chrome DLP, Microsoft Purview Endpoint DLP, Edge for Business, or CASB policy restricts uploads to `enterprise.gemini.google.com` or `enterprise.gemini.cloud.google` | Never bypass corporate DLP for confidential data. Work with InfoSec to allowlist the managed tenant URL paired with browser **Tenant Restrictions**, stage approved `starter_pack/` files in a sanctioned Drive or SharePoint folder, or use the facilitator's `starter_pack/fallback_paste_pack.md` strictly with synthetic content |
| "Issue setting up your Google Sandbox" | Browser profile signed in to multiple conflicting Google accounts | Open an Incognito window or a dedicated Chrome or Edge for Business work profile signed in only to the attendee's work account |
| Lab 7 cleanup cannot delete Gmail or Outlook drafts via prompt | Gmail connector does not expose a delete-draft action, or IT blocked Outlook Delete tools | Have attendees discard test drafts directly inside **Gmail > Drafts > Discard drafts** or **Outlook > Drafts** |
