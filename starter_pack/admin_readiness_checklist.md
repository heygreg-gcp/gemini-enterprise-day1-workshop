# Gemini Day 1 workshop: IT administrator readiness checklist

**Audience:** Cloud identity, billing, Google Workspace or Microsoft 365, and information security administrators  
**Timing:** Complete three to five business days before the workshop (allow 10 business days for Microsoft 365 Entra ID app review and Conditional Access)  
**Product documentation:** See the [Administrator guide overview](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin) and [Manage users, groups, and licenses](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/assign-licenses).  
**Last updated:** December 29, 2026

Complete these six verification gates before workshop day so every attendee signs in cleanly, operates inside least-privilege boundaries, and finishes all hands-on labs on pace.

## Six mandatory Day 1 pre-workshop gates

Confirm each requirement and record owner sign-off below:

- [ ] **1. Tenant residency, identity lock, and Security Group:** Confirm your Gemini Enterprise software-as-a-service (SaaS) tenant is provisioned on **Global** data residency with **two to three Google-account admins** on the provisioning call (flag any conflicting Workspace EAP on the same Customer ID). Because Customer ID residency binding (1:1:1) and Cloud Identity versus pure BYOID choices are permanent—and deleting an instance wipes all agents and settings—use a non-production Customer ID if regional residency or regulated compliance attestations are required (check [Gemini Enterprise release notes](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/release-notes)). Verify the Gemini Admin group is a flat Cloud Identity **Security Group**.
- [ ] **2. Cloud Billing, `global (Global)` licenses, and spend guardrails:** Link Cloud Billing, open **Cloud Console > Gemini Enterprise > Plans and billing > Distribute Licenses**, add an explicit seat allocation to **`global (Global)`**, and confirm seats appear in [Gemini Admin Console](https://gemini.admin.google.com). Confirm seats are not dual-used concurrently on legacy customer-project Gemini Enterprise and Gemini Agent. Review pooled quotas in [Quotas and overages for plans](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/quotas-and-overages), and keep **Pay-as-you-go usage above quota** set to **Off** for the workshop.
- [ ] **3. Workshop user assignment and browser proxy baseline:** Keep **Auto-assign** turned **Off** and assign licenses explicitly to your **Workshop User Group** under **Gemini Admin Console > Directory**. Set proxy **Do Not Isolate** plus WebSockets on required FQDNs (including `fonts.googleapis.com` and `fonts.gstatic.com`), and pair URL allowlisting with browser **Tenant Restrictions**. For WIF tenants emitting **Groups assigned to the application**, use a **flat Entra group** (nested Entra groups are not resolved).
- [ ] **4. Base productivity suite enabled (Track A or Track B):**
  - **Track A (Google Workspace):** Enable the seven Google Workspace connectors, enforce **Organization = Block** and **Access for new tools = Block** before adding your **Workshop User Group** override, and scope **Smart features in other Google products** and trusted API controls strictly to your workshop Organizational Unit (OU) or group.
  - **Track B (Microsoft 365):** Verify the official **Gemini Enterprise** Application ID (`83280004-773d-476e-ae7c-ba67206b5af1`) and Verified Publisher in Google Cloud documentation, instantiate the Service Principal via Microsoft Graph PowerShell (`New-MgServicePrincipal`), set **Assignment required? = Yes**, assign the **Workshop User Group**, then grant InfoSec-approved consent (or configure a single-tenant **Bring Your Own App** with minimal scopes). Scope any approved Conditional Access, Continuous Access Evaluation (CAE), Token Protection, or SharePoint Unmanaged Device exceptions (which apply at the `Office 365` resource level) **exclusively to dedicated, non-privileged synthetic pilot accounts** with phishing-resistant multi-factor authentication (MFA) retained and a sunset date.
- [ ] **5. Deny-by-default tool governance, plugins, and third-party models:** Review **Default access for connectors** (binary global toggle: **Allow connector access** or **Don't allow connector access**), then configure **Organization = Block** and **Access for new tools = Block** per connector inside **Library > Connectors > Manage access**—keeping irreversible send, delete, sharing, or directory-write tools set to **Block** before creating scoped **Allow** or **Ask** rules for the **Workshop User Group**. For Track A workshops, block Drive external sharing, permission, and delete tools while keeping approved draft-create tools set to **Ask**. Keep **Enable skill security scanning = On** (25 to 30 second spinner on **Save skill**), keep org-wide skill sharing **Off**, keep **Plugins = Off**, and keep **Third-party and partner models** **Off**.
- [ ] **6. Positive and negative Day-0 smoke tests:** Sign in as a **non-admin** test user in a dedicated work browser profile using the exact company `/cid/` or WIF link. Confirm base connectors show **Connected**, run one grounded prompt, confirm **Gemini Notebook** opens (when enabled in your tenant; otherwise skip the closeout sprint), and verify `starter_pack/` files download cleanly (or stage them in an IT-approved Drive or SharePoint folder paired with browser Tenant Restrictions). Run **negative checks** live in chat: verify a blocked irreversible tool (such as sending email) and disabled workshop write tools (Drive sharing, permission, and delete tools on Track A, and CLI writes) are denied by Agent Gateway, and verify an unassigned non-pilot user cannot sign in or receive a license.

## Post-workshop and optional Day 2 handoff

These checks are outside the Day 1 workshop gates and apply only when moving into a Crawl pilot or optional Day 2 clinic:

- **Crawl pilot exit and production governance:** Before enabling unattended Monday-morning briefings (especially on Track B or BYOID tenants), third-party partner models, 63-day audit archival, or org-wide Skills Catalog operations, complete **Post-workshop pilot and rollout governance** in [Facilitator and support kit](../facilitator_and_enablement_kit.md).
- **Optional Day 2 clinics:** When delivering connector or migration clinics after Day 1, review [Day 2: Scale and migrate](../day2_overview.md).

## Stakeholder sign-off

Record pre-workshop readiness approval from each owner before distributing the attendee sign-in link:

| Sign-off domain | Owner name | Approved date | Notes |
| :--- | :--- | :--- | :--- |
| Cloud Identity or Microsoft Entra ID | | | |
| Cloud Billing and spend guardrails | | | |
| Information security and data loss prevention | | | |
| Workshop lead or facilitator | | | |
