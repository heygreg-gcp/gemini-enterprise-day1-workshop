# Admin setup: Track B (Microsoft 365)

**Audience:** Microsoft Entra ID administrators, Microsoft 365 administrators, and Gemini Administrators
**Prerequisite:** Complete Steps 1 and 2 of [Admin setup and prerequisites](setup_gemini.md) first
**Official documentation reference:** For OAuth options, delegated Microsoft Graph permissions, and filter behavior, see the official [Microsoft 365 connector overview](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365), [Microsoft 365 configuration guide](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365/third-party-config), and [Set up a Microsoft 365 data store](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365/set-up-data-store). *(Those public guides currently illustrate the Google Cloud Console **Data Stores** workflow; the screens and Entra hardening steps below capture the **Gemini Admin Console** **Library > Connectors** workflow and live pilot testing.)*
**Last updated:** December 28, 2026

Complete these steps if your attendees use Outlook, Calendar, OneDrive, SharePoint Online, and Microsoft Teams. If your organization uses zero Google Workspace licenses, first disable or block the seven individual Google Workspace connectors in **Library > Connectors** so attendees do not select unlicensed Workspace apps.

## Understand pure Microsoft 365 and Entra ID (WIF) topology

Organizations running 100% Microsoft 365 with zero Google Workspace licenses do not need Google Workspace seats. Review these four distinct planes before beginning setup so you never conflate your login application with your Microsoft Graph connector:

1. **Admin plane (no-cost Cloud Identity Free):** Provision two or more dedicated Cloud Identity Free administrator accounts (in [Google Admin Console](https://admin.google.com)) inside your flat Admin Security Group. Protect these break-glass admin accounts with phishing-resistant 2-Step Verification (2SV), privileged access management (PAM) credential vaulting, and Joiner-Mover-Leaver (JML) offboarding controls. WIF federated identities cannot administer `admin.google.com` or join Google Groups directly.
2. **Entra Enterprise App #1 (WIF SSO login):** Handles employee sign-in via Security Assertion Markup Language (SAML) or OpenID Connect (OIDC) to `https://auth.cloud.google/signin-callback/locations/global/workforcePools/<POOL_ID>/providers/<PROVIDER_ID>` (redirecting to `enterprise.gemini.cloud.google/cid/<CONFIG_ID>`). Map `google.subject` and `google.groups` (note that Entra emits **Group Object ID GUIDs** rather than display names), set **Assignment required = Yes** strictly for your pilot group, and configure group claims to emit only **Groups assigned to the application** if users belong to more than 150 Entra groups (SAML) or 200 groups (OIDC)—this requires a **flat Entra group** because nested Entra groups are not resolved in the emitted claim.
3. **WIF license assignment and group scoping:** Because WIF users are federated just-in-time and do not pre-exist in Google Workspace Directory, coordinate with your Google onboarding engineer to assign licenses to your WIF pilot group principal (or gate access strictly at Entra App #1 with **Assignment required = Yes** before using auto-assignment—remember that enabling **Auto-assign** still licenses any Cloud Identity account that signs in outside Entra App #1) and confirm how your WIF group maps inside Gemini Admin Console **Manage access > Groups**.
4. **Entra Enterprise App #2 (Microsoft 365 Graph connector):** Separate from WIF login—this is the **Gemini Enterprise** Microsoft Graph application (`83280004-773d-476e-ae7c-ba67206b5af1`) configured below.

## Configure Microsoft 365 in Gemini Admin Console

1. In [Gemini Admin Console](https://gemini.admin.google.com), open **Library > Connectors**, locate **Microsoft 365**, and select **Set up**.
2. Complete the **Authorize Microsoft 365** dialog using the recommended Day 1 workshop defaults listed in the following table (cross-check the latest delegated scope table in [Microsoft 365 configuration](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365/third-party-config)), then select **Set up**:

| Field | Recommended Day 1 value | Guidance |
| :--- | :--- | :--- |
| **Display name** | `Microsoft 365` | Keep the default label so workshop prompts match the connector name attendees see |
| **Authentication method** | `OAuth 2.0 (Google Managed)` | Fastest zero-secret setup (Entra enterprise app display name: **Gemini Enterprise**, Application ID `83280004-773d-476e-ae7c-ba67206b5af1`; always verify the App ID and Microsoft Verified Publisher in official Google Cloud documentation before onboarding). Choose **Bring Your Own App** (Web platform, redirect URI `https://vertexaisearch.cloud.google.com/oauth-redirect`, single-tenant client secret with rotation) if security requires minimal delegated Graph scopes—**read-only pilot baseline:** `openid`, `profile`, `offline_access`, `User.Read`, `User.ReadBasic.All`, `Contacts.Read`, `Mail.Read`, `Calendars.Read`, `Files.Read.All`, `Sites.Read.All`, `Chat.Read`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `ChannelMessage.Read.All`; **optional Lab 2 and Lab 5 write scopes:** upgrade to `Mail.ReadWrite` (unsent drafts) and `Files.ReadWrite.All` (OneDrive drafts), and add `Sites.ReadWrite.All` only if SharePoint writes are in scope |
| **Microsoft 365 Environment Type** | `Standard` | Leave at default for commercial tenants |
| **Picker Config Provider** | Unchecked (for Google Managed Standard) | Leave unchecked when using Google-managed OAuth on Standard Microsoft 365. Check this option only when configuring **Bring Your Own App** or a US Sovereign Cloud (GCC High) so the Microsoft 365 file picker inherits your custom Entra OAuth client and sovereign endpoints |
| **Microsoft 365 Cloud Environment** | `Standard / GCC` | Leave at default unless operating in a sovereign government cloud |
| **Site URL Filter** and **Path Filter** | Blank (or one filter only) | Leave blank for non-regulated test tenants, or set **Site URL Filter ONLY** to a dedicated SharePoint pilot site (or **Path Filter ONLY** for specific OneDrive or SharePoint paths). **Critical warning:** These filters apply **connector-globally** to every user across SharePoint and OneDrive only (Outlook, Teams, and Entra tools are unaffected), **Site URL Filter** excludes personal OneDrive for all users, and setting both filters enforces AND logic—never combine a SharePoint Site URL Filter with a OneDrive Path Filter |

The following screenshot shows the **Authorize Microsoft 365** setup dialog configured with these recommended defaults:

![Gemini Admin Console Authorize Microsoft 365 setup modal showing Display name Microsoft 365, OAuth 2.0 Google Managed selected, Standard environment defaults, and optional Site URL and Path filters](images/28_gac_m365_setup_modal.png)

## Complete Entra ID hardening before signing in to Manage access

Complete all five Entra checks below before opening **Manage access** in Gemini Admin Console:

1. **Verify and instantiate the Service Principal (PowerShell CLI required — never via a Tier-0 admin sign-in):** Saving **Set up** in Gemini Admin Console does not create a Service Principal in Entra ID yet. Verify the official Application ID (`83280004-773d-476e-ae7c-ba67206b5af1`) and Microsoft Verified Publisher in Google Cloud documentation, then instantiate the Service Principal via Microsoft Graph PowerShell (`New-MgServicePrincipal -AppId "83280004-773d-476e-ae7c-ba67206b5af1"`). Never sign in as a Tier-0 Entra Global Administrator or Cloud Application Administrator inside Gemini **Manage access** to trigger Service Principal creation, which exposes privileged admin tokens to broad delegated Graph scopes.
2. **Enforce User Assignment BEFORE consent (prevents unauthorized access and `AADSTS50105`):**
   * **Option A (Click-through Microsoft Entra admin center):** Open **Enterprise applications > Gemini Enterprise > Properties**, confirm **Application ID** matches `83280004-773d-476e-ae7c-ba67206b5af1`, switch **Assignment required?** to **Yes**, and select **Save**. Then open **Manage > Users and groups**, select **+ Add user/group**, and assign strictly your **Workshop User Group**.
   * **Option B (PowerShell CLI):** Run `Update-MgServicePrincipal -ServicePrincipalId "<SP_OBJECT_ID>" -AppRoleAssignmentRequired:$true` and assign your pilot group via `New-MgServicePrincipalAppRoleAssignedTo`.

The following Microsoft Entra admin center **Properties** screen highlights the verified **Application ID**, the **Assignment required?** toggle (shown before switching from **No** to **Yes**), and the **Save** button:

![Microsoft Entra admin center Enterprise Application Properties page for Gemini Enterprise showing Application ID 83280004-773d-476e-ae7c-ba67206b5af1, placeholder tenant Object ID, Assignment required toggle, and Save button](images/46_entra_assignment_required.png)

3. **Grant InfoSec-approved consent (prevents `AADSTS90094`):** Because the Google-managed app requests high-privilege delegated scopes requiring administrator approval (see the full list in [Microsoft 365 connector overview](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365)), review the scopes with InfoSec first. If InfoSec rejects broad multi-tenant scopes, switch to single-tenant **Bring Your Own App** with the minimal scopes above. Otherwise, grant consent using either path:
   * **Option A (Click-through Microsoft Entra admin center):** Confirm **Assignment required? = Yes** is saved first, then open **Security > Permissions** on **Gemini Enterprise** and select **Grant admin consent for [Org]**.
   * **Option B (PowerShell CLI — scoped per-user grants):** Script per-user delegated grants via `New-MgOauth2PermissionGrant -ConsentType Principal` for each pilot user in your Workshop User Group.

The following Microsoft Entra admin center **Permissions** screen highlights **Security > Permissions** and the **Grant admin consent** action on **Gemini Enterprise**:

![Microsoft Entra admin center Enterprise Application Permissions page for Gemini Enterprise showing Security Permissions selected, Admin consent and User consent tabs, and the Grant admin consent button](images/47_entra_permissions_consent.png)

4. **Audit all five Conditional Access and M365 perimeter layers (prevents `AADSTS53003` and Scheduled Task failures):** Agent Gateway calls Microsoft Graph from dynamic Google Cloud IPs against `Office 365`, Exchange Online, SharePoint Online, and Teams (logged under **Non-interactive user sign-ins** in Entra). **Critical security boundary:** Entra Conditional Access exclusions targeting `Office 365` apply at the **`Office 365` resource level across all sessions** for excluded users. Scope any approved exception **exclusively to dedicated, non-privileged synthetic pilot Microsoft 365 accounts** inside your **Workshop User Group**, retain phishing-resistant multi-factor authentication (MFA), and enforce a documented sunset date across these five layers: (1) Device compliance or trusted-location Conditional Access targeting `All cloud apps` or `Office 365`, (2) Continuous Access Evaluation (CAE) **Strict Location Enforcement**, (3) Entra **Token Protection** (session binding), (4) **Sign-in Frequency (SIF)** policies (short SIF intervals expire refresh tokens with `AADSTS50173` or `AADSTS70043` and interrupt unattended **Lab 4 Scheduled Tasks**), and (5) **SharePoint Admin Center > Access Control > Unmanaged Devices**.
5. **Check Purview Sensitivity Labels and pre-provision OneDrive:** Purview labels applying Azure Rights Management (RMS) encryption make `.docx` and `.xlsx` files unreadable via Graph; instruct attendees to use unencrypted `General` or `Public` files or synthetic `starter_pack/` files. On brand-new Microsoft 365 accounts, personal OneDrive sites return `404 ResourceNotFound: User's mysite not found` until provisioned—have test users open OneDrive once in a browser tab (roughly 30 seconds) or run `Request-SPOPersonalSite -UserEmails "<pilot1@example.com>"` in SharePoint Online Management Shell.

## Harden Microsoft 365 tool policies (deny-by-default allowlist)

1. **Lock down Organization default first:** Open **Manage access** on **Microsoft 365**, select **Organization**, select **Sign in** using a **dedicated, non-privileged pilot account** from your **Workshop User Group** (never a Tier-0 Entra administrator account), and select **Refresh tools** to load the current tool catalog. Set **Set all tools = `Block`**, set **Access for new tools = `Block`**, and select **Save**.
2. **Apply explicit allowlist to Workshop User Group:** Under **Apply settings to > Groups**, select your **Workshop User Group**, confirm **Set all tools = `Block`** and **Access for new tools = `Block`** as your starting baseline, then explicitly enable only the workshop allowlist: set read-only Mail, Calendar, OneDrive, SharePoint, Teams, and Directory read tools to **`Allow`**, and set **`Outlook Create Draft Message`** plus approved OneDrive or SharePoint document create and edit actions to **`Ask`**. Leave **all remaining tools** at **`Block`**—including all **Entra directory write tools**, **`Outlook Send Mail`**, **`Outlook Send Draft Message`**, **`Outlook Forward Message`**, inbox rule writes, **`MailboxSettings`** writes, **Teams send and settings writes**, **SharePoint sharing and permission writes**, and all destructive **`Delete`** tools—then select **Save**.

The following modal illustrates the unhardened initial default state before applying these **`Block`** and **`Ask`** policies:

![Gemini Admin Console Microsoft 365 access modal showing group scoping, Refresh tools, Set all tools selector, and per-tool Allow, Allow if safe, Ask, and Block controls (shown in its initial unhardened default state before switching policies to Block or Ask)](images/29_gac_m365_manage_access.png)

## Troubleshoot Track B Microsoft 365 errors

Use the following reference table to resolve Microsoft Entra ID and OneDrive setup errors before Day 1:

| Symptom or error | Likely cause | Resolution |
| :--- | :--- | :--- |
| **Gemini Enterprise** missing from Entra ID `Enterprise applications` | Saving **Set up** in Gemini Admin Console does not instantiate the Entra Service Principal | Verify `83280004-773d-476e-ae7c-ba67206b5af1` in Google Cloud docs and run `New-MgServicePrincipal -AppId "83280004-773d-476e-ae7c-ba67206b5af1"` in Microsoft Graph PowerShell |
| `AADSTS90094` or `AADSTS65001` ("Need admin approval") | Tenant blocks end-user consent or high-privilege Graph scopes require admin consent | Set **Assignment required? = Yes**, assign the pilot group, and switch to single-tenant **Bring Your Own App**, select **Grant admin consent**, or script `New-MgOauth2PermissionGrant -ConsentType Principal` per pilot user |
| `AADSTS50105` | Attendees are not assigned to **Gemini Enterprise** or the WIF SSO app in Entra ID | Assign the Workshop User Group to both Entra App #1 (WIF SSO) and Entra App #2 (**Gemini Enterprise**) |
| `AADSTS53003`, `AADSTS53000`, `AADSTS50173`, or `AADSTS70043` | Conditional Access, CAE Strict Location, Token Protection, Sign-in Frequency, or SharePoint Unmanaged Device policy blocks Agent Gateway IPs | Inspect Interactive and Non-interactive Entra sign-in logs for `83280004-773d-476e-ae7c-ba67206b5af1`; scope approved exceptions strictly to dedicated synthetic pilot accounts with MFA retained and a sunset date |
| `ResourceNotFound: User's mysite not found` | New Microsoft 365 test account has never opened OneDrive | Have the test user sign in to OneDrive once or run `Request-SPOPersonalSite` in SharePoint PowerShell |
| Lab 7 cleanup cannot delete Outlook drafts via prompt | IT blocked Outlook Delete tools | Have attendees discard test drafts directly inside **Outlook > Drafts** |

Next step: Return to [Admin setup and prerequisites](setup_gemini.md) and complete optional Step 4 (Day 2 connectors, if in scope), then Steps 5 and 6 (optional sandbox data and Day-0 smoke test).
