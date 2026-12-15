# Gemini Day 1 value workshop: admin setup and prerequisites

**Audience:** Customer IT administrators, Cloud Identity or Microsoft Entra ID administrators, and Cloud Billing administrators
**Timing:** Complete three to five business days before the Day 1 workshop (allow one to two weeks for Microsoft 365 Entra ID app review, Conditional Access, and Workforce Identity Federation onboarding)
**Printable sign-off sheet:** Hand the one-page [IT administrator Day-0 readiness checklist (PDF)](starter_pack/admin_readiness_checklist.pdf) ([Markdown](starter_pack/admin_readiness_checklist.md)) to Identity, Billing, and Security owners for quick sign-off
**Last updated:** December 15, 2026

## Prepare your environment for Day 1 value

Gemini runs as a Google-managed software-as-a-service (SaaS) instance bound one-to-one to your organization's Customer ID, rather than an indexed project inside your own Google Cloud organization. Completing these administrator steps before the workshop helps every attendee sign in cleanly and work against approved pilot data from the first minute.

Unlike earlier deployments that relied on batch-indexed Cloud Storage data stores, Gemini connects live to your enterprise systems through governed Model Context Protocol (MCP) and OAuth connectors. Every task runs inside an ephemeral, zero-credential cloud sandbox behind Agent Gateway, and administrators configure access once in [Gemini Admin Console](https://gemini.admin.google.com).

The following architecture diagram illustrates how Model Armor, the isolated zero-credential task environment, Agent Gateway, and human approval prompts protect every user task:

![Gemini task protection architecture showing prompts screened by Model Armor entering an isolated zero-credential task environment, routing through Agent Gateway for policy enforcement and token injection before reaching enterprise apps, with human-in-the-loop approvals for sensitive actions](images/01_task_protection_architecture.png)

## Confirm prerequisites before setup

Confirm every item in the following checklist before running the configuration steps:

| Requirement | Owner | Verified state required for workshop |
| :--- | :--- | :--- |
| Tenant allowlisting and provisioning | Google onboarding team and Customer IT admin | Dedicated Google-Hosted Project (GHP) provisioned on Global data residency; Customer ID bound permanently |
| Cloud Identity Admin Security Group | Workspace or Cloud Identity admin | One flat Google Group with the **Security** label enabled and zero nested non-security groups ([turn on the Security label](https://support.google.com/a/answer/10607394)) |
| Workshop User Group | Identity admin | One Google Group (Cloud Identity) or Workforce Identity Federation (WIF) group principal containing all workshop attendees |
| Cloud Billing account and licenses | Cloud Billing admin and GHP Admin | Active Cloud Billing account linked to the GHP with assigned Enterprise Standard, Enterprise Plus, or Pay-as-you-go (PAYG) seats |
| Identity provider readiness | Identity admin | Cloud Identity Google accounts active, or Workforce Identity Federation (WIF) pool and provider (Microsoft Entra ID or Okta) configured with your Google onboarding team; **note:** WIF tenants still use a no-cost Cloud Identity Free Customer ID and Admin Security Group to administer Gemini Admin Console |
| Web browser and network allowlist | Customer IT admin | Attendees have access to Gemini on web in a dedicated, non-incognito Chrome or Microsoft Edge for Business work profile (exclude the desktop app during December web pilots to keep endpoint policy and data loss prevention [DLP] enforcement scoped to managed browsers); pair URL allowlisting with browser **Tenant Restrictions** (`RestrictSigninToPattern`, `X-GoogApps-Allowed-Domains`, or Entra Tenant Restrictions v2) so employees cannot sign in to personal consumer tenants; allow HTTPS and WebSockets to `enterprise.gemini.google.com`, `enterprise.gemini.cloud.google` (WIF), `gemini.admin.google.com`, `auth.cloud.google` (WIF), `vertexaisearch.cloud.google.com`, `accounts.google.com`, `login.microsoftonline.com`, `docs.cloud.google.com`, `*.googleapis.com`, `*.gstatic.com`, `*.googleusercontent.com`, your WIF identity provider domain (for example, `*.okta.com`), plus `admin.google.com`, `console.cloud.google.com`, and `shell.cloud.google.com` for administrators |

### Confirm data residency, compliance, and pilot containment

As of December 9, 2026, Gemini launches on the **Global** region only. Regional data residency (United States and European Union), customer-managed encryption keys (CMEK), ISO certifications, SOC and PCI DSS compliance attestations, and HIPAA eligibility (subject to an executed Business Associate Agreement [BAA] and covered-service scope) target Q1 2027. Target dates and roadmap items are informational only and subject to change. Review these governance points with your security team before binding a production Customer ID:

* **Data privacy, training, and persistence:** Your Google Cloud Agreement, Service Specific Terms, and Cloud Data Processing Addendum (CDPA) govern customer prompts, workspace files, and task outputs; Google does not use this Customer Data to train Google's foundation models without your permission. Opt-in third-party partner models (such as Anthropic Claude on Google Cloud) and Pre-GA or Preview features (such as BigQuery and Custom MCP) are governed by their respective Service Specific Terms and partner terms and are excluded from standard general availability (GA) Service Level Agreements (SLAs) and compliance scopes. Memory entries, Projects, Scheduled Tasks, and Notebooks persist in your Global GHP until deleted; do not include confidential or regulated data in in-product **Send feedback** reports.
* **Global-to-regional migration planning:** Because your Customer ID binds permanently one-to-one to the Global GHP (multi-instance development and production support targets Q1 2027), confirm the Q1 2027 regional migration path with your Google onboarding team before binding a primary production Customer ID, or run December pilots in a dedicated non-production Customer ID if strict regional isolation is required.
* **Pilot data containment:** Use non-regulated pilot accounts or restrict SharePoint and OneDrive scope during December workshops. Confirm with your Google onboarding team how to export Cloud Audit Logs from your GHP to your security information and event management (SIEM) system.

### Understand pure Microsoft 365 and Entra ID (WIF) topology

Organizations running 100% Microsoft 365 with zero Google Workspace licenses do not need Google Workspace seats. Review these four distinct planes before beginning setup so you never conflate your login application with your Microsoft Graph connector:

1. **Admin plane (no-cost Cloud Identity Free):** Provision two or more dedicated Cloud Identity Free administrator accounts (in [Google Admin Console](https://admin.google.com)) inside your flat Admin Security Group. Protect these break-glass admin accounts with phishing-resistant 2-Step Verification (2SV), privileged access management (PAM) credential vaulting, and Joiner-Mover-Leaver (JML) offboarding controls. WIF federated identities cannot administer `admin.google.com` or join Google Groups directly.
2. **Entra Enterprise App #1 (WIF SSO login):** Handles employee sign-in via Security Assertion Markup Language (SAML) or OpenID Connect (OIDC) to `https://auth.cloud.google/signin-callback/locations/global/workforcePools/<POOL_ID>/providers/<PROVIDER_ID>` (redirecting to `enterprise.gemini.cloud.google/cid/<CONFIG_ID>`). Map `google.subject` and `google.groups` (note that Entra emits **Group Object ID GUIDs** rather than display names), set **Assignment required = Yes** strictly for your pilot group, and configure group claims to emit only **Groups assigned to the application** if users belong to more than 150 Entra groups (SAML) or 200 groups (OIDC)—note that **Groups assigned to the application** requires a **flat Entra group** because nested Entra groups are not resolved in the emitted claim.
3. **WIF license assignment and group scoping:** Because WIF users are federated just-in-time and do not pre-exist in Google Workspace Directory, coordinate with your Google onboarding engineer to assign licenses to your WIF pilot group principal (or gate access strictly at Entra App #1 with **Assignment required = Yes** before using auto-assignment—remember that enabling **Auto-assign** still licenses any Cloud Identity account that signs in outside Entra App #1) and confirm how your WIF group maps inside Gemini Admin Console **Manage access > Groups**.
4. **Entra Enterprise App #2 (Microsoft 365 Graph connector):** Separate from WIF login—this is the **Gemini Enterprise** Microsoft Graph application (`83280004-773d-476e-ae7c-ba67206b5af1`) configured in Step 3 Track B below.

### Run a one-minute Security Group check

Delegated Gemini Administrator assignment fails if your admin group lacks the Cloud Identity **Security** label or nests a standard group inside it. Keep your onboarding details ready (Customer ID `Cxxxxxxxx`, Admin Security Group email, Cloud Billing Account ID, and WIF pool or provider IDs if using Bring Your Own Identity [BYOID]) and complete this verification in [Google Admin Console](https://admin.google.com):

1. Open **Directory > Groups** and select your designated Gemini Admin group.
2. Confirm the **Security** badge displays next to the group name. If it is missing, select **Group information > Labels** and enable **Security**.
3. Open **Members** and confirm the group is flat (direct admin users only, with zero nested non-security groups).

## Step 1: Link billing and assign workshop licenses

If your organization already holds Gemini Enterprise seats on an existing Google Cloud project, move unassigned seats to your new GHP. The administrator running this step must hold **Billing Account Administrator** (`roles/billing.admin`) or **Billing Account User** (`roles/billing.user`) on the target Cloud Billing account, belong to the **Cloud Identity Admin Security Group** (which holds `roles/billing.projectManager` on the GHP to link billing), hold `roles/serviceusage.serviceUsageAdmin` and `roles/serviceusage.serviceUsageConsumer` on a dedicated admin or quota project (`QUOTA_PROJECT_ID`), and hold `roles/discoveryengine.admin` on any legacy project when unassigning active users.

Follow these steps to link billing and provision attendee seats (complete license moves at least two business days before the workshop because subscription seat retraction is limited to once per Pacific calendar day). Every configuration in this guide pairs a click-through Console walkthrough with its command-line equivalent where both exist; the initial Google-Hosted Project (GHP) billing link below is one of two steps in this kit where a command-line call is required because GHPs sit outside your Cloud Organization's Console project picker until linked:

1. **Enable Cloud Billing API and link your billing account to the GHP:**
   * **Option A (Click-through Google Cloud Console — enable API and verify after linking):** In Google Cloud Console inside a dedicated admin or quota project you manage (never a shared production application project), open **APIs & Services > Library**, search for **Cloud Billing API** (`cloudbilling.googleapis.com`), and select **Enable**. Because the newly provisioned GHP sits outside your Cloud Organization's Console project picker before linking, run the one-time Cloud Shell command in Option B to attach billing, then complete Steps 3 to 8 in Google Cloud Console and Gemini Admin Console.
   * **Option B (Command line — Google Cloud Shell):** Open Google Cloud Shell in your dedicated admin or quota project, set your quota project explicitly, enable the Cloud Billing API, and link your billing account to the GHP ID shared during onboarding (`project-xxxxxxxxxxxxx`). The command below passes the short-lived bearer token via a process-substituted curl config so the token never appears in process command-line arguments:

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

6. In Gemini Admin Console, open **Directory** ([Gemini Admin Console Directory](https://gemini.admin.google.com/directory?active_tab=users)) to review active subscriptions and explicitly assign licenses to your Cloud Identity workshop attendees via **+ Assign license** (for pure WIF tenants, follow the WIF group-principal licensing guidance in the topology section above):

![Gemini Admin Console Directory page showing active Subscriptions summary, Auto-assign control, Organization Users and Groups tabs, and the Assign license button](images/05_gac_directory_subscriptions_users.png)

7. **Keep Auto-assign OFF for bounded pilot workshops:** Because **Auto-assign licenses** grants a license to any Cloud Identity user who signs in (without group filtering—even on hybrid WIF tenants where Cloud Identity accounts exist outside Entra App #1), keep it **Off** during a 30-person December pilot so only approved workshop attendees receive seats. Enable **Auto-assign** only for broad org-wide rollouts:

![Gemini Admin Console Auto-assign licenses modal showing the Auto-assign toggle enabled, subscription selector dropdown, and Save button](images/06_gac_directory_auto_assign.png)

8. Open **Billing** in the Gemini Admin Console navigation menu to confirm your active subscription quantity and monthly Cloud Billing linkage:

![Gemini Admin Console Billing page confirming active Gemini Enterprise subscription seat quantity and Google Cloud monthly invoice billing notice](images/07_gac_billing_verification.png)

## Step 2: Configure core governance and model settings

Configure feature controls, spend limits, and optional models once in Gemini Admin Console so workshop attendees can complete every exercise without hitting disabled toggles or surprise overages.

Verify the following settings in [Gemini Admin Console](https://gemini.admin.google.com) under **Configurations**:

![Gemini Admin Console Configurations General view showing Memory, Skills, Plugins, Default access for connectors, Web search and browsing, Google models, and Third-party and partner models controls](images/23_gac_configurations_general.png)

* **Feature controls (least-privilege defaults):** Verify **Memory**, **Skills**, and **Connectors** are toggled **On**. Set **Default access for connectors** to **`Block`** so unconfigured connectors never inherit open permissions. Keep **Plugins** toggled **Off** by default until InfoSec and Legal approve partner terms for specific plugins. Enable **Web search and browsing** only for cohorts that require it (such as Zero-Connector Fallback attendees)—web search sends query terms outside your tenant perimeter under Google Search grounding terms, and pairing outbound browsing with live enterprise connectors widens indirect prompt-injection exposure, so keep browsing restricted for high-sensitivity cohorts.
* **Skill governance and code review (`Library > Skills`):** Google's automated upload scan checks archive integrity and known malware, and every task runs inside an isolated zero-credential container—but customer IT and AppSec still own code review of embedded `scripts/` and prompt review of `SKILL.md` before sharing Skills across teams. Open **Gemini Admin Console > Library > Skills** to inventory user-created Skills, inspect `SKILL.md` and scripts, **disable** risky copies, or **delete** non-compliant Skills (or turn off **Configurations > General > Skills** if policy restricts self-service uploads). Prohibit uploading untrusted external `.zip` archives, keep shared Drive, SharePoint, or Git **Skills Catalogs** read-only for general employees and write-restricted to approved maintainers, and note that because user-uploaded `.zip` Skills are independent copies, patching a bug requires disabling stale copies in **Library > Skills** and having owners select **More options (`...`) > Replace skill**.
* **Human approval gates:** Prefer explicit **`Allow`**, **`Ask`**, and **`Block`** policies over **`Allow if safe`** for auditable enterprise pilots so tool behavior is deterministic and easy to verify. Keep **`Ask`** policies active on approved draft and document-create actions so attendees test real approval cards during the workshop. Note for security reviews: **`Ask`** pauses outside the sandbox for user review, though users can select sticky **`Always allow`** on an `Ask` tool (therefore, always set truly irreversible or privileged tools to **`Block`**); **`Allow if safe`** runs actions classified as low-risk automatically without prompting.
* **Mandatory spend guardrails (set before enabling overages or third-party models):** Keep **Pay-as-you-go usage above quota** set to **Off** during bounded subscription pilots unless explicitly required. If enabling overage billing or third-party models, open Google Cloud Console under **Gemini Enterprise > Usage & Spending**, set a **Project monthly spend limit** (for example, \$500 for a 30-person pilot), and configure **Limit any single-user's quota** (for example, `1x` to `2x` multiplier) *before* toggling on **Pay-as-you-go usage above quota**. Note that in-flight tasks can complete before spend limits take effect, and hard per-user pay-as-you-go spend caps target Q1 2027 (roadmap targets are informational only, subject to change without notice, and are not purchasing commitments).
* **Third-party and partner models (optional, default off):** Gemini 4 models (Auto smart routing, Carbon, Neon, and Hydrogen) are included in your pooled quota by default. Third-party models are **default off**—they launch off regardless of release channel and stay off until an administrator enables them under **Configurations > General > Third-party and partner models** (**Anthropic Claude Opus 5.5** and **Claude Sonnet 5.5**, subject to regional availability and partner release terms). Usage is excluded from pooled subscription seat quota: subscription customers must turn on **Pay-as-you-go Usage Above Quota** on the **Usage & spend** page (after setting a **Project monthly spend limit**), and usage is billed separately on the Google Cloud invoice at published third-party pricing. Third-party models carry distinct partner terms, service-level agreement (SLA) scopes, Model Armor screening boundaries, Cloud Audit Log fields, and compliance or regional residency scopes compared to Gemini 4—confirm InfoSec, Privacy, Legal, and Procurement approval with your Google onboarding team first, then wait at least 15 minutes after enabling for the model selector to refresh:

![Gemini Admin Console Third-party and partner models section expanded showing Google models on, the Important billing info banner, and the Anthropic Claude Opus 5.5 opt-in toggle](images/24_gac_configurations_3p_models.png)

The following Google Cloud Console **Usage & Spending** screen shows where administrators configure overage billing, per-user pooled quota multipliers, and monthly project spend caps:

![Google Cloud Console Gemini Enterprise Usage & Spending screen highlighting Pay-as-you-go usage above quota, Limit any single-user quota multiplier, Project monthly spend limit, and pooled quota details](images/08_cloud_console_usage_spending.png)

## Step 3: Enable your base productivity suite connector

Every customer workshop runs on one of two base productivity tracks: **Track A (Google Workspace)** or **Track B (Microsoft 365)**. Enable the matching suite in Gemini Admin Console under **Library > Connectors** (`/genai-library?active_tab=connectors`) before the session so attendees authenticate their own accounts cleanly on Day 1.

The following Gemini Admin Console screen shows the **Library > Connectors** catalog where administrators enable connectors, select **Manage access**, or add custom MCP servers:

![Gemini Admin Console Library Connectors view showing the Connectors, Agents, and Skills tabs, connector rows with Manage access buttons, and the Add MCP Server button](images/09_gac_library_connectors.png)

When configuring **Manage access** on any third-party connector, follow a strict **two-step deny-by-default sequence**: first lock down the **Organization** default (`Set all tools = Block` and `Access for new tools = Block`) so non-pilot users never inherit open write access, then add a **Groups** override strictly for your **Workshop User Group** with tool-by-tool governance policies (**Allow**, **Allow if safe**, **Ask**, or **Block**). Note that the following modal illustrates the initial unhardened default layout before you switch policies to **`Block`** and **`Ask`**:

![Gemini Admin Console connector access modal showing tool-by-tool approval explanation, Admin Sign in button, and Access for new tools selector across Allow, Allow if safe, Ask, and Block (shown in its initial unhardened default state before switching policies to Block or Ask)](images/10_gac_connector_access_policy.png)

### Track A: Configure Google Workspace connectors

Complete these steps if your attendees use Gmail, Calendar, Drive, Docs, Sheets, Slides, and Chat:

1. In Gemini Admin Console, open **Library > Connectors** and enable each individual Google Workspace connector required for the workshop: **Google Drive**, **Google Docs**, **Google Sheets**, **Google Slides**, **Gmail**, **Google Calendar**, and **Google Chat**.
2. **Lock down Organization defaults unconditionally first:** Open **Manage access** on each enabled Google Workspace connector, set **Organization** defaults to **`Set all tools = Block`** and **`Access for new tools = Block`**, and save. Then add a **Groups** override strictly for your **Workshop User Group** (keeping **`Access for new tools = Block`**): allow read tools, keep Gmail **Create Draft** and approved Docs, Sheets, or Slides draft-create tools set explicitly to **`Ask`** (so Lab 5 triggers a Gateway-enforced permission card in addition to the Skill's Phase 2 pause), and explicitly set irreversible or external-delivery actions to **`Block`**—including Gmail send, Drive external sharing and permission writes (note that Google Drive governs permissions and edits across Docs, Sheets, and Slides), Calendar external attendee invites, Chat org-wide or external posting, and all destructive delete tools. Seeing a small number of unreleased Gmail or Chat actions remain off is expected.
3. Confirm in [Google Admin Console](https://admin.google.com) (**Directory > Users > Licenses**) that every attendee has an active Google Workspace license. Scope **Smart features in other Google products** and (if your organization enforces **Security > Access and data control > API controls**) trusted Gemini Workspace app approvals strictly to your pilot Organizational Unit (OU) or Workshop User Group rather than tenant-wide.
4. Note for governance reviews: enabling the Google Drive connector permits Docs, Sheets, and Slides file operations for authorized users, so govern Drive, Docs, Sheets, and Slides write tools together. Under **Configurations > Google Workspace**, review **Workspace Intelligence sources** and **Workspace data permissions** (flagged **Beta** in Gemini Admin Console as of December 2026) to confirm allowed agent sharing and access policies:

![Gemini Admin Console Configurations Google Workspace tab showing Workspace Intelligence sources and Workspace data permissions Beta controls](images/25_gac_configurations_workspace.png)

### Track B: Configure Microsoft 365 unified connector and Entra ID

Complete these steps if your attendees use Outlook, Calendar, OneDrive, SharePoint Online, and Microsoft Teams (if your organization uses zero Google Workspace licenses, first disable or block the seven individual Google Workspace connectors in **Library > Connectors** so attendees do not select unlicensed Workspace apps):

1. In Gemini Admin Console, open **Library > Connectors**, locate **Microsoft 365**, and select **Set up**.
2. Complete the **Authorize Microsoft 365** dialog using the recommended Day 1 workshop defaults listed in the following table, then select **Set up**:

| Field | Recommended Day 1 value | Guidance |
| :--- | :--- | :--- |
| **Display name** | `Microsoft 365` | Keep the default label so workshop prompts match the connector name attendees see |
| **Authentication method** | `OAuth 2.0 (Google Managed)` | Fastest zero-secret setup (Entra enterprise app display name: **Gemini Enterprise**, Application ID `83280004-773d-476e-ae7c-ba67206b5af1`; always verify the App ID and Microsoft Verified Publisher in official Google Cloud documentation before onboarding, and note that this multi-tenant app requests 48 delegated Microsoft Graph scopes covering Mail, Calendar, Files, Sites, Teams, Chat, Tasks, and Directory and Groups). Choose **Bring Your Own App** (Web platform, redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`, single-tenant client secret with calendarized expiry and rotation) if security requires minimal delegated Graph scopes—**read-only pilot baseline:** `openid`, `profile`, `offline_access`, `User.Read`, `User.ReadBasic.All`, `Contacts.Read`, `Mail.Read`, `Calendars.Read`, `Files.Read.All`, `Sites.Read.All`, `Chat.Read`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `ChannelMessage.Read.All`; **optional Lab 2 and Lab 5 write scopes:** upgrade to `Mail.ReadWrite` (unsent drafts) and `Files.ReadWrite.All` (OneDrive drafts), and add `Sites.ReadWrite.All` only if SharePoint writes are in scope |
| **Microsoft 365 Environment Type** | `Standard` | Leave at default for commercial tenants |
| **Picker Config Provider** | Unchecked (for Google Managed Standard) | Leave unchecked when using Google-managed OAuth on Standard Microsoft 365. Check this option only when configuring **Bring Your Own App** or a US Sovereign Cloud (GCC High) so the Microsoft 365 file picker inherits your custom Entra OAuth client and sovereign endpoints. As of December 2026, Gemini **Projects** supports **Add files > Microsoft 365** on Track B, while **Gemini Notebook** uses local upload, Google Drive, web links, or Copied text |
| **Microsoft 365 Cloud Environment** | `Standard / GCC` | Leave at default unless operating in a sovereign government cloud |
| **Site URL Filter** and **Path Filter** | Blank (or one filter only) | Leave blank for non-regulated test tenants, or set **Site URL Filter ONLY** to a dedicated SharePoint pilot site (or **Path Filter ONLY** for specific OneDrive or SharePoint paths). **Critical warning:** These filters apply **connector-globally** to every user across SharePoint and OneDrive only (Outlook, Teams, and Entra tools are unaffected), **Site URL Filter** excludes personal OneDrive for all users, and setting both filters enforces AND logic—never combine a SharePoint Site URL Filter with a OneDrive Path Filter or the empty intersection blocks 100% of SharePoint and OneDrive access |

The following screenshot shows the **Authorize Microsoft 365** setup dialog configured with these recommended defaults:

![Gemini Admin Console Authorize Microsoft 365 setup modal showing Display name Microsoft 365, OAuth 2.0 Google Managed selected, Standard environment defaults, and optional Site URL and Path filters](images/28_gac_m365_setup_modal.png)

3. **Complete Microsoft Entra ID Service Principal provisioning, assignment, consent, Conditional Access, and Purview checks BEFORE signing in to Gemini Manage access:**
   * **Verify and instantiate the Service Principal (PowerShell CLI required — never via a Tier-0 admin sign-in):** Saving **Set up** in Gemini Admin Console does not create a Service Principal in Entra ID yet. First confirm the official Application ID (`83280004-773d-476e-ae7c-ba67206b5af1`) and Microsoft Verified Publisher in Google Cloud documentation, then instantiate the Service Principal via Microsoft Graph PowerShell (`New-MgServicePrincipal -AppId "83280004-773d-476e-ae7c-ba67206b5af1"`). This is the second command-line-only step in this kit—never sign in as a Tier-0 Entra Global Administrator or Cloud Application Administrator inside Gemini **Manage access** to trigger Service Principal creation, which exposes privileged admin tokens to 48 delegated Graph scopes.
   * **Enforce User Assignment BEFORE consent (prevents unauthorized access and `AADSTS50105`):**
     * **Option A (Click-through Microsoft Entra admin center):** Open **Enterprise applications > Gemini Enterprise > Properties**, confirm **Application ID** matches `83280004-773d-476e-ae7c-ba67206b5af1`, switch **Assignment required?** to **Yes**, and select **Save**. Then open **Manage > Users and groups**, select **+ Add user/group**, and assign strictly your **Workshop User Group**.
     * **Option B (PowerShell CLI):** Run `Update-MgServicePrincipal -ServicePrincipalId "<SP_OBJECT_ID>" -AppRoleAssignmentRequired:$true` and assign your pilot group via `New-MgServicePrincipalAppRoleAssignedTo`.

The following Microsoft Entra admin center **Properties** screen highlights the verified **Application ID** (`83280004-773d-476e-ae7c-ba67206b5af1`), the **Assignment required?** toggle (shown before switching from **No** to **Yes**), and the **Save** button:

![Microsoft Entra admin center Enterprise Application Properties page for Gemini Enterprise showing Application ID 83280004-773d-476e-ae7c-ba67206b5af1, placeholder tenant Object ID, Assignment required toggle, and Save button](images/46_entra_assignment_required.png)

   * **Grant InfoSec-approved consent (prevents `AADSTS90094`):** Because the Google-managed app requests high-privilege delegated scopes requiring administrator approval (including `Group.ReadWrite.All`, `Sites.Manage.All`, `Mail.Send`, `OnlineMeetingTranscript.Read.All`, and `User.Read.All`), review the 48 delegated scopes with InfoSec first. If InfoSec rejects broad multi-tenant scopes, switch to single-tenant **Bring Your Own App** with the minimal scopes listed above. Otherwise, grant consent using either path:
     * **Option A (Click-through Microsoft Entra admin center):** Confirm **Assignment required? = Yes** is saved first, then open **Security > Permissions** on **Gemini Enterprise** and select **Grant admin consent for [Org]** so tenant user-consent restrictions don't block non-admin attendees.
     * **Option B (PowerShell CLI — scoped per-user grants):** Script per-user delegated grants via `New-MgOauth2PermissionGrant -ConsentType Principal` for each pilot user in your Workshop User Group (note that `-ConsentType Principal` applies per individual user principal and must be scripted across your pilot group).

The following Microsoft Entra admin center **Permissions** screen highlights **Security > Permissions** and the **Grant admin consent** action on **Gemini Enterprise**:

![Microsoft Entra admin center Enterprise Application Permissions page for Gemini Enterprise showing Security Permissions selected, Admin consent and User consent tabs, and the Grant admin consent button](images/47_entra_permissions_consent.png)

   * **Audit all five Conditional Access and M365 perimeter layers (prevents `AADSTS53003` and Scheduled Task failures):** Agent Gateway calls Microsoft Graph from dynamic Google Cloud IPs against `Office 365`, Exchange Online, SharePoint Online, and Teams (logged under **Non-interactive user sign-ins** in Entra). **Critical security boundary:** Entra Conditional Access exclusions targeting `Office 365` apply at the **`Office 365` resource level across all sessions** for excluded users, not only to Gemini calls. Scope any approved exception **exclusively to dedicated, non-privileged synthetic pilot Microsoft 365 accounts** inside your **Workshop User Group** (never to employees' primary corporate or executive accounts), retain phishing-resistant multi-factor authentication (MFA), and enforce a documented sunset date across these five layers: (1) Device compliance or trusted-location Conditional Access targeting `All cloud apps` or `Office 365`, (2) Continuous Access Evaluation (CAE) **Strict Location Enforcement**, (3) Entra **Token Protection** (session binding), (4) **Sign-in Frequency (SIF)** policies (short SIF intervals expire refresh tokens with `AADSTS50173` or `AADSTS70043` and interrupt unattended **Lab 4 Scheduled Tasks**), and (5) **SharePoint Admin Center > Access Control > Unmanaged Devices** ("Block" or "Allow limited web-only access").
   * **Check Microsoft Purview Sensitivity Labels (RMS encryption):** Purview labels that apply Azure Rights Management (RMS) encryption make `.docx` and `.xlsx` files unreadable via Graph and crash spreadsheet scripts. Instruct attendees to use unencrypted `General` or `Public` files or the synthetic `starter_pack/` files during workshops.
   * **Pre-provision OneDrive for newly created test accounts:** On brand-new Microsoft 365 accounts, Exchange mailboxes provision automatically, while personal OneDrive sites return `404 ResourceNotFound: User's mysite not found` until provisioned. Complete either path before the workshop:
     * **Option A (Click-through browser sign-in):** Have each brand-new test user sign in to OneDrive once in a browser tab (takes roughly 30 seconds).
     * **Option B (SharePoint PowerShell CLI):** Run `Request-SPOPersonalSite -UserEmails "<pilot1@example.com>"` in SharePoint Online Management Shell to pre-provision personal OneDrive sites across a test cohort.

4. **Harden Microsoft 365 tool policies using a strict deny-by-default allowlist (mandatory before pilot):**
   * **Step 4a (Lock down Organization default first):** Open **Manage access** on **Microsoft 365**, select **Organization**, select **Sign in** using a **dedicated, non-privileged pilot account** from your **Workshop User Group** (never a Tier-0 Entra administrator account), and select **Refresh tools** to load the full catalog (154 tools as of December 2026). Set **Set all tools = `Block`**, set **Access for new tools = `Block`**, and select **Save**. This prevents licensed users outside your pilot group from inheriting open write defaults.
   * **Step 4b (Apply explicit allowlist to Workshop User Group):** Under **Apply settings to > Groups**, select your **Workshop User Group**, confirm **Set all tools = `Block`** and **Access for new tools = `Block`** as your starting baseline, then explicitly enable only the workshop allowlist: set read-only Mail, Calendar, OneDrive, SharePoint, Teams, and Directory read tools to **`Allow`**, and set **`Outlook Create Draft Message`** plus approved OneDrive or SharePoint document create and edit actions to **`Ask`**. Leave **all remaining tools** at **`Block`**—including all **Entra directory write tools** (`Entra Add Group Member`, `Entra Add Group Owner`, `Entra Create Group`, `Entra Update Group`), **`Outlook Send Mail`**, **`Outlook Send Draft Message`**, **`Outlook Forward Message`**, **`Outlook Create Inbox Rule`**, **`Outlook Update Inbox Rule`**, **`MailboxSettings`** writes, **Teams send and settings writes** (`Teams Send Channel Message`, `Teams Send Chat Message`, `Teams Update Team`, `Teams Update Channel`), **SharePoint sharing and permission writes**, and all destructive **`Delete`** tools—then select **Save**. Note that the following modal illustrates the unhardened initial default state before applying these **`Block`** and **`Ask`** policies:

![Gemini Admin Console Microsoft 365 access modal showing group scoping, Refresh tools, Set all tools selector, and per-tool Allow, Allow if safe, Ask, and Block controls (shown in its initial unhardened default state before switching policies to Block or Ask)](images/29_gac_m365_manage_access.png)

## Step 4: Enable optional Day 2 enterprise connectors (if in scope)

If your engagement includes a Day 2 connector or platform-migration clinic, enable only the targeted systems listed in [Day 2: Scale and migrate](day2_overview.md) and [Day 2A: Enterprise connectors](day2_enterprise_connectors.md):

* **BigQuery (Public Preview):** Point the connector at the customer Google Cloud Billing Project ID hosting the dataset, enable `bigquery.googleapis.com` via **APIs & Services > Library** or `gcloud` (which activates the managed remote BigQuery MCP endpoint automatically—no separate `gcloud beta services mcp` command is needed), grant project-level `roles/bigquery.jobUser`, `roles/mcp.toolUser`, and `roles/serviceusage.serviceUsageConsumer` via **IAM & Admin > IAM** (with an expiry IAM condition) or `gcloud`, and grant **`roles/bigquery.dataViewer` strictly at the workshop dataset level** via BigQuery Studio **+ Share > Manage permissions** (or `GRANT` on schema for Cloud Identity groups, or `bq update --source` for WIF `principalSet://...` principals using Entra Group Object ID GUIDs).
* **Atlassian MCP (v2):** Enable **Atlassian MCP** for Jira and Confluence Cloud. Do not use the deprecated Rovo connector.
* **Salesforce, ServiceNow, or Slack:** Enable the corresponding connector in Gemini Admin Console (point Salesforce and ServiceNow at sandbox instances for December pilots, lock down **Organization** defaults and **Access for new tools = Block** before scoping to your Workshop User Group). For ServiceNow, use per-user OAuth with Authorization Code grant, redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`, and short-lived pilot credentials rotated after the workshop.
* **Custom MCP servers (Preview), Snowflake-managed MCP, and Retail ERP:** Configure remote HTTPS MCP servers (including Cloud Storage remote MCP, Snowflake-managed MCP servers, or SAP S/4HANA and Workday Cloud Run MCP wrappers) over OAuth 2.0 with Proof Key for Code Exchange (PKCE) enabled and HTTP Basic headers disabled inside Gemini Admin Console, then wait 10 minutes before testing. Never register internal endpoints with **Authentication: None**. For built-in Retail and enterprise resource planning (ERP) apps, enable **Oracle NetSuite (GA)** or **Shopify (Preview)** directly under **Library > Connectors** with deny-by-default tool policies.

## Step 5: Prepare optional synthetic sandbox data

Attendees gain the highest Day 1 value working on their own non-sensitive inbox, calendar, and project files. Have IT and AppSec inspect every archive inside `starter_pack/` (check `SKILL.md` and `scripts/` inside each `.zip` file) before distributing the folder to employees so attendees on empty test accounts, restricted environments, or Lab 5 exercises have vetted, ready-to-use files:

* **Lab 0 workspace seeder (`workshop-seed-data.zip`):** Connected Track A or Track B attendees on empty test accounts upload this archive under **Customize > Skills > + Add skill > Upload** (do not unzip it; allow roughly 15 seconds for the automated safety scan), select **Use now**, and populate four realistic synthetic documents inside a **Gemini Workshop Sandbox** folder in three to four minutes end to end (about 90 seconds of generation time). Zero-Connector Fallback attendees skip this seeder and use the pre-built PDFs below.
* **Lab 5 sample spreadsheet (`variance_sample.xlsx` and `variance_sample.csv`) and department workbooks (`role_workbooks/`):** A five-row synthetic regional sales revenue workbook for verifying exact calculations and approval gates, plus five downloadable department `.xlsx` workbooks (Finance, Sales, Human Resources, Legal, and IT Operations) matching `starter_pack/role_prompt_pack.md`.
* **Fallback and Gemini Notebook sample PDFs (`q4_operational_priorities_plan.pdf`, `customer_escalation_sla_policy.pdf`, and `sample_rfp_cymbal_retail.pdf`):** Three single-page synthetic business documents for Zero-Connector Fallback attendees, Lab 6 Projects, and the **Gemini Notebook** closeout sprint.
* **Backup Skills (`backup_skills/exec-meeting-prep.zip` and `backup_skills/variance-action-check.zip`):** Pre-built safety-net Skill archives for facilitators if an attendee falls behind in Lab 3 or Lab 5.
* **Optional BigQuery demo setup (`setup_bigquery_demo.sql`):** Copies Google's public `thelook_ecommerce` tables into a pilot dataset with 30-day table expiration, dataset-scoped viewer setup, and full IAM teardown commands for Day 2A (Module 1).
* **Optional Day 2 migration practice files (`migration_samples/`):** Complete synthetic Claude exports (Memories with scrub drills, Project, Custom Skill `.zip` and `SKILL.md`, HTML Artifact, and Schedule prompt), Glean Auto mode and Workflow mode exports, plain-text `customer_escalation_sla_policy.md`, and `README.md` for running Day 2B and Day 2C without live legacy accounts.

## Step 6: Run a five-minute Day-0 smoke test

Complete this verification as one non-admin test attendee at least 24 hours before the workshop:

1. Copy the exact end-user sign-in link from [Gemini Admin Console](https://gemini.admin.google.com) **Home** using the **Copy link** button:
   * **Cloud Identity sign-in link:** `https://enterprise.gemini.google.com/cid/<CONFIG_ID>`
   * **BYOID (WIF) sign-in link:** `https://auth.cloud.google/signin/locations/global/workforcePools/<POOL_ID>/providers/<PROVIDER_ID>?continueUrl=https://enterprise.gemini.cloud.google/cid/<CONFIG_ID>`
   * **Important:** Never distribute bare `https://enterprise.gemini.google.com` or bare `https://enterprise.gemini.cloud.google` without the `/cid/<CONFIG_ID>` path—bare root URLs return HTTP 404 for Enterprise tenants.

The following Gemini Admin Console **Home** screenshot highlights the tenant sign-in link card and **Copy link** button alongside the main navigation menu:

![Gemini Admin Console Home page showing the tenant sign-in URL card with the Copy link button, setup checklist actions, and main navigation menu](images/27_gac_home_signin_link.png)

2. Open a dedicated Chrome or Edge for Business work profile (avoid mixing personal and work accounts in one browser profile) and sign in as the test attendee.
3. In the main navigation menu, select **Customize > Connectors** and verify that the base suite (Google Workspace apps or Microsoft 365) connects without permission errors.
4. Run three positive smoke checks and two negative governance checks:
   * **Positive check 1 (Read grounding):** `What meetings are on my calendar this week, and what are my three most recent files?`
   * **Positive check 2 (Approval gate):** `Create a short draft outline for a quarterly kickoff in a new document, and do not share it.`
   * **Positive check 3 (Notebook):** Open **Gemini Notebook** in the main navigation menu (check under **1 more** if collapsed) and confirm `+ New notebook` loads cleanly.
   * **Negative check 1 (Blocked irreversible action):** Prompt the test user to send a test email to an internal address and confirm Agent Gateway denies the blocked send action rather than sending or prompting to send.
   * **Negative check 2 (Bounded pilot access):** Sign in with one **unassigned non-pilot** user account and confirm the user is denied access and does not receive an auto-assigned license.
5. Confirm Gemini returns grounded results, pauses for approval when governed by **`Ask`**, blocks disallowed write actions, blocks unassigned users, and opens Gemini Notebook cleanly. Share the verified sign-in link with attendees in the calendar invite.

## Troubleshoot common pre-workshop issues

Use the following reference table to resolve setup errors before the session starts:

| Symptom or error | Likely cause | Resolution |
| :--- | :--- | :--- |
| HTTP 404 after attendee signs in | Attendee opened bare `enterprise.gemini.google.com` or `enterprise.gemini.cloud.google`, lacks a license, or lacks group access (or WIF Entra >150-group claim overage) | Share the full `/cid/<CONFIG_ID>` or WIF URL, confirm license assignment, verify group membership, and scope Entra App #1 group claims to **Groups assigned to the application** |
| "Couldn't load workspace configuration" or "Couldn't load projects" after sign-in | Seats were purchased on the Cloud Billing account, but zero seats were distributed to the Global region on the GHP | Open Google Cloud Console **Gemini Enterprise > Plans and billing > Distribute Licenses**, add a **global (Global)** seat distribution to your GHP ID, select **Submit**, and have the attendee refresh |
| HTTP 404 when admin opens `gemini.admin.google.com` or a subpath | Admin session is not authenticated to Google Admin Console first, or a non-existent subpath such as `/home` or `/library` was typed directly | Sign in to [Google Admin Console](https://admin.google.com) in the same browser window, open root [Gemini Admin Console](https://gemini.admin.google.com), and move between pages using the main navigation menu |
| Billing link API returns HTTP 403 or 400 | Admin lacks `roles/billing.projectManager` on the GHP, `cloudbilling.googleapis.com` is disabled, empty `$QUOTA_PROJECT_ID`, or duplicated `billingAccounts/` prefix | Set `gcloud config set project`, confirm admin is in GHP Admin Security Group, enable `cloudbilling.googleapis.com`, strip any `billingAccounts/` prefix, and check the once-per-Pacific-day seat retraction limit |
| **Gemini Enterprise** missing from Entra ID `Enterprise applications` | Saving **Set up** in Gemini Admin Console does not instantiate the Entra Service Principal | Verify the official Application ID (`83280004-773d-476e-ae7c-ba67206b5af1`) in Google Cloud documentation and run `New-MgServicePrincipal -AppId "83280004-773d-476e-ae7c-ba67206b5af1"` in Microsoft Graph PowerShell (never sign in with a Tier-0 Entra administrator account inside Gemini **Manage access**) |
| Microsoft Entra ID error `AADSTS90094` or `AADSTS65001` ("Need admin approval") | Tenant blocks end-user consent or high-privilege delegated Graph scopes require admin consent | Set **Assignment required? = Yes**, assign the pilot group, and either switch to single-tenant **Bring Your Own App** with minimal scopes, select **Grant admin consent**, or script `New-MgOauth2PermissionGrant -ConsentType Principal` per pilot user on **Gemini Enterprise** (`83280004-773d-476e-ae7c-ba67206b5af1`) |
| Microsoft Entra ID error `AADSTS50105` | Workshop attendees are not assigned to **Gemini Enterprise** or the WIF SSO app in Entra ID | Assign the workshop user group to both Entra App #1 (WIF SSO) and Entra App #2 (**Gemini Enterprise**) in Microsoft Entra admin center |
| Microsoft Entra ID error `AADSTS53003`, `AADSTS53000`, `AADSTS50173`, or `AADSTS70043` | Conditional Access (device compliance, trusted IP, CAE Strict Location, Token Protection, or Sign-in Frequency) or SharePoint Unmanaged Device policy blocks Agent Gateway's dynamic cloud IPs | Inspect both **Interactive** and **Non-interactive** Entra sign-in logs for `83280004-773d-476e-ae7c-ba67206b5af1`; remember `Office 365` exclusions apply across all sessions for excluded users, so scope approved exceptions strictly to dedicated, non-privileged synthetic pilot accounts with phishing-resistant MFA retained and a hard sunset date |
| OneDrive error `ResourceNotFound: User's mysite not found` | Newly created Microsoft 365 test account has never opened OneDrive | Have the test user sign in to OneDrive once (or run `Request-SPOPersonalSite` in SharePoint PowerShell) before the workshop |
| Corporate browser data loss prevention (DLP) blocks local `.zip`, `.xlsx`, or `.pdf` uploads | Chrome DLP, Microsoft Purview Endpoint DLP, Edge for Business, or cloud access security broker (CASB) policy restricts uploads to `enterprise.gemini.google.com` or `enterprise.gemini.cloud.google` | Never bypass corporate DLP for confidential data. Work with InfoSec to allowlist the managed tenant URL paired with browser **Tenant Restrictions** (`RestrictSigninToPattern`, `X-GoogApps-Allowed-Domains`, or Entra Tenant Restrictions v2), stage approved `starter_pack/` files in a sanctioned Drive or SharePoint folder for Track A and Track B (Labs 0 to 5), or obtain InfoSec sign-off to use **Add text**, **Copied text**, or **Create manually** strictly with synthetic `starter_pack/` content |
| Workspace connector returns "service not enabled" | Attendee has Cloud Identity Free without a Google Workspace license, or Workspace API Controls block the app | Assign a Workspace license in **Directory > Users > Licenses** (or disable Workspace connectors on pure M365 tenants) and trust Gemini Workspace apps under **Security > Access and data control > API controls** |
| BigQuery returns `403 Permission Denied` | Missing Identity and Access Management (IAM) role (`bigquery.jobUser`, dataset-level `bigquery.dataViewer`, `mcp.toolUser`, or `serviceUsageConsumer`), wrong project ID, `bigquery.googleapis.com` disabled, VPC Service Controls block, or WIF `principalSet://` mismatch | Verify the three project-level roles plus dataset-level `bigquery.dataViewer` (using Console or `bq update --source` with Entra Group Object ID GUID for WIF), confirm `bigquery.googleapis.com` is enabled on the customer billing project, and check VPC-SC ingress rules |
| Custom MCP OAuth fails (`org_internal`, invalid PKCE, or first-call delegation error) | Google Auth Platform OAuth requires Google Accounts (incompatible with pure Entra ID or Okta WIF-only principals), PKCE or HTTP Basic misconfigured in Gemini Admin Console, or tested within 10 minutes of saving | Enable PKCE and disable HTTP Basic header in Gemini Admin Console **+ Add MCP Server**, wait 10 minutes, retry in a new task, and use an Entra ID or Okta App Registration OAuth 2.0 flow for pure WIF tenants |
| Slack disconnects after connecting a third tenant | Slack enforces a limit of two active OAuth tokens per user, workspace, and OAuth client | Disconnect unused test tenants and reconnect Slack under **Customize > Connectors** |
| Claude models missing from model selector | Propagation delay after enabling third-party models, or PAYG overages not enabled | Confirm a Project monthly spend limit and Pay-as-you-go overages are enabled in Cloud Console **Usage & Spending**, wait 15 minutes after toggling Claude on, and refresh the browser tab |
| "Issue setting up your Google Sandbox" | Browser profile signed in to multiple conflicting Google accounts | Open a dedicated Chrome or Edge for Business work profile signed in only to the attendee's work account |
| Lab 7 cleanup cannot delete Gmail or Outlook drafts via prompt | Gmail connector does not expose a delete-draft action, or IT blocked Outlook Delete tools | Have attendees discard test drafts directly inside **Gmail > Drafts > Discard drafts** or **Outlook > Drafts** |
