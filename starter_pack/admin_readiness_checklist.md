# Gemini Day 1 workshop: IT administrator readiness checklist

**Audience:** Cloud identity, billing, Google Workspace or Microsoft 365, and information security administrators  
**Timing:** Complete three to five business days before the workshop (allow 10 business days for Microsoft 365 Entra ID app review, Conditional Access, and Day 2 enterprise connectors)  
**Last updated:** December 22, 2026

Complete these six verification gates before workshop day so every attendee signs in cleanly, operates inside least-privilege boundaries, and finishes all hands-on labs on pace.

## Six mandatory pre-workshop gates

Confirm each requirement and record owner sign-off below:

- [ ] **1. Tenant residency, Security Group, and SIEM audit export:** Confirm your Gemini Enterprise software-as-a-service (SaaS) tenant is provisioned on **Global** data residency. Because Customer ID binding is permanent, use a non-production Customer ID if regional residency, customer-managed encryption keys (CMEK), SOC 2, ISO 27001, PCI DSS, or HIPAA is required. Verify the Gemini Admin group is a flat Cloud Identity **Security Group** (never a standard Google Group or individual email) and confirm Google-Hosted Project (GHP) Cloud Audit Logs export to your security information and event management (SIEM) system.
- [ ] **2. Cloud Billing, `global (Global)` licenses, and spend guardrails:** Link Cloud Billing, open **Cloud Console > Gemini Enterprise > Plans and billing > Distribute Licenses**, add an explicit seat allocation to **`global (Global)`**, and confirm seats appear in [Gemini Admin Console](https://gemini.admin.google.com). Keep **Pay-as-you-go usage above quota** set to **Off** for bounded subscription pilots—or configure a **Project monthly spend limit** and **Limit any single-user's quota** multiplier before enabling any overage or pay-as-you-go billing.
- [ ] **3. Bounded pilot user assignment:** Keep **Auto-assign** turned **Off** for bounded pilot cohorts and assign licenses explicitly to your **Workshop User Group** under **Gemini Admin Console > Directory**. For Workforce Identity Federation (WIF) tenants scoping Entra App #1 group claims to **Groups assigned to the application**, use a **flat Entra group** (nested Entra groups are not resolved in token claims).
- [ ] **4. Base productivity suite enabled (Track A or Track B):**
  - **Track A (Google Workspace):** Enable the seven Google Workspace connectors, enforce **Organization = Block** and **Access for new tools = Block** before adding your **Workshop User Group** override, and scope **Smart features in other Google products** and trusted API controls strictly to your pilot Organizational Unit (OU) or group.
  - **Track B (Microsoft 365):** Verify the official **Gemini Enterprise** Application ID (`83280004-773d-476e-ae7c-ba67206b5af1`) and Verified Publisher in Google Cloud documentation, instantiate the Service Principal via Microsoft Graph PowerShell (`New-MgServicePrincipal`), set **Assignment required? = Yes**, assign the **Workshop User Group**, then grant InfoSec-approved consent (or configure a single-tenant **Bring Your Own App** with minimal scopes). Scope any approved Conditional Access, Continuous Access Evaluation (CAE), Token Protection, or SharePoint Unmanaged Device exceptions (which apply at the `Office 365` resource level) **exclusively to dedicated, non-privileged synthetic pilot accounts** with phishing-resistant multi-factor authentication (MFA) retained and a hard sunset date.
- [ ] **5. Deny-by-default tool governance, plugins, and third-party models:** Review **Default access for connectors** (binary global toggle: **Allow connector access** or **Don't allow connector access**), then configure **Organization = Block** and **Access for new tools = Block** per connector inside **Library > Connectors > Manage access**—keeping irreversible send, delete, sharing, or directory-write tools set to **Block** before creating scoped **Allow** or **Ask** rules for the **Workshop User Group**. Keep **Enable skill security scanning = On** (causes the 25 to 30 second spinner on **Save skill**), **Plugins = Off**, and **Third-party and partner models** (Claude 5.5) **Off** unless InfoSec, Legal, and Procurement approve partner terms and spend caps.
- [ ] **6. Positive and negative Day-0 smoke tests:** Sign in as a **non-admin** test user in a dedicated work browser profile using the exact company `/cid/` or WIF link (note `?authuser=N` when multiple Google accounts share a profile). Confirm base connectors show **Connected**, run one grounded prompt, confirm **Gemini Notebook** opens (when enabled in your tenant; otherwise skip the closeout sprint), and verify `starter_pack/` files download cleanly (or stage them in an IT-approved Drive or SharePoint folder paired with browser Tenant Restrictions). Run two **negative checks**: verify a blocked irreversible tool (such as sending email) is denied by Agent Gateway, and verify an unassigned non-pilot user cannot sign in or receive a license.

## Optional Day 2 readiness checks (when in scope)

Complete only the items matching your planned Day 2 clinic:

- [ ] **Day 2A (BigQuery Preview):** Run `starter_pack/setup_bigquery_demo.sql` strictly in a dedicated isolated pilot project with a 50 GB/day `QueryUsagePerUserPerDay` cap. Grant the three minimal project-level Identity and Access Management (IAM) roles (`roles/bigquery.jobUser`, `roles/mcp.toolUser`, `roles/serviceusage.serviceUsageConsumer`) with a time-bounded expiry condition, plus dataset-scoped `roles/bigquery.dataViewer` on the pilot dataset only. Set **`Execute Sql = Block`** (permitting only `Execute Sql Readonly` and metadata reads) for read-only pilots.
- [ ] **Day 2A (Custom MCP Preview, Snowflake MCP, and Retail ERP):** Register remote HTTPS Model Context Protocol (MCP) servers (including Cloud Storage remote MCP, Snowflake-managed MCP with `SYSTEM_EXECUTE_SQL` `read_only: true` and hyphenated account hostname, or SAP and Workday Cloud Run wrappers) using **OAuth 2.0** with **Proof Key for Code Exchange (PKCE)** enabled and **HTTP Basic Authentication** disabled, wait 10 minutes before testing, enforce a deny-by-default tool allowlist, and never register internal endpoints with **Authentication: None**. For built-in Retail ERP connectors (**Oracle NetSuite GA** or **Shopify Preview**), target sandbox stores with write and delete tools blocked or gated by **`Ask`**.
- [ ] **Day 2B, 2C, or 2D (Migrations):** Have one volunteer builder export one live asset 48 hours ahead of time to confirm vendor export rights, stage a read-only Drive, SharePoint, or Git **Skills Catalog**, and validate any Wave 2 Glean MCP bridge in a non-production sandbox using a dedicated read-only `/mcp/<server_name>` endpoint (never `/mcp/default`) with scopes restricted to `MCP`, `SEARCH`, and `DOCUMENTS`.

## Stakeholder sign-off

Record pre-workshop readiness approval from each owner before distributing the attendee sign-in link:

| Sign-off domain | Owner name | Approved date | Notes |
| :--- | :--- | :--- | :--- |
| Cloud Identity or Microsoft Entra ID | | | |
| Cloud Billing and spend guardrails | | | |
| Information security and data loss prevention | | | |
| Workshop lead or facilitator | | | |
