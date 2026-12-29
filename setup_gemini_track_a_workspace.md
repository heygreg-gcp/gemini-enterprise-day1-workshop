# Admin setup: Track A (Google Workspace)

**Audience:** Google Workspace administrators and Gemini Administrators
**Prerequisite:** Complete Steps 1 and 2 of [Admin setup and prerequisites](setup_gemini.md) first
**Product documentation:** See [Connectors in Gemini](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/connectors) and [Security, safety, and data governance](https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/security-and-data).
**Last updated:** December 29, 2026

Complete these steps if your workshop attendees use Gmail, Calendar, Drive, Docs, Sheets, Slides, and Chat. When configuring **Manage access** on any connector, follow a strict **two-step deny-by-default sequence**: lock down the **Organization** default (`Set all tools = Block` and `Access for new tools = Block`) first, then add a **Groups** override strictly for your **Workshop User Group**.

The following modal illustrates the initial unhardened default layout before you switch policies to **`Block`** and **`Ask`**:

![Gemini Admin Console connector access modal showing tool-by-tool approval explanation, Admin Sign in button, and Access for new tools selector across Allow, Allow if safe, Ask, and Block (shown in its initial unhardened default state before switching policies to Block or Ask)](images/10_gac_connector_access_policy.png)

## Enable and harden the seven Google Workspace connectors

1. In [Gemini Admin Console](https://gemini.admin.google.com), open **Library > Connectors** and enable each individual Google Workspace connector required for the workshop: **Google Drive**, **Google Docs**, **Google Sheets**, **Google Slides**, **Gmail**, **Google Calendar**, and **Google Chat**.
2. **Lock down Organization defaults unconditionally first:** Open **Manage access** on each enabled Google Workspace connector, set **Organization** defaults to **`Set all tools = Block`** and **`Access for new tools = Block`**, and save.
3. **Add a scoped Workshop User Group override (keeping `Access for new tools = Block`):** Allow read tools, keep Gmail **Create Draft** and approved Docs, Sheets, or Slides draft-create tools set explicitly to **`Ask`** (so Lab 5 triggers a Gateway-enforced permission card in addition to the Skill's Phase 2 pause), and explicitly set irreversible or external-delivery actions to **`Block`**—including Gmail send, Drive external sharing and permission writes (note that Google Drive governs permissions and edits across Docs, Sheets, and Slides), Calendar external attendee invites, Chat org-wide or external posting, and all destructive delete tools. Seeing a small number of unreleased Gmail or Chat actions remain off is expected.
4. Confirm in [Google Admin Console](https://admin.google.com) (**Directory > Users > Licenses**) that every attendee has an active Google Workspace license. Scope **Smart features in other Google products** and (if your organization enforces **Security > Access and data control > API controls**) trusted Gemini Workspace app approvals strictly to your workshop organizational unit (OU) or Workshop User Group rather than tenant-wide.
5. Under **Configurations > Google Workspace**, review **Workspace Intelligence sources** and **Workspace data permissions** (flagged **Beta** in Gemini Admin Console as of December 2026) to confirm allowed agent sharing and access policies:

![Gemini Admin Console Configurations Google Workspace tab showing Workspace Intelligence sources and Workspace data permissions Beta controls](images/25_gac_configurations_workspace.png)

## Troubleshoot Track A Workspace errors

Use the following reference rows if Workspace connectors fail during the Day-0 smoke test:

| Symptom or error | Likely cause | Resolution |
| :--- | :--- | :--- |
| Workspace connector returns "service not enabled" | Attendee has Cloud Identity Free without a Google Workspace license, or Workspace API Controls block the app | Assign a Workspace license in **Directory > Users > Licenses** and trust Gemini Workspace apps under **Security > Access and data control > API controls** |
| Disabled Drive tool still wrote files | Sandbox-to-Drive sync behavior or tool-group policy mismatch | Block mutating Drive write tools inside **Library > Connectors > Manage access**, confirm sandbox-to-Drive sync restrictions with your Google onboarding team, and re-test live in chat |
| Lab 7 cleanup cannot delete Gmail drafts via prompt | Gmail connector does not expose a delete-draft action | Have attendees discard test drafts directly inside **Gmail > Drafts > Discard drafts** |

Next step: Return to [Admin setup and prerequisites](setup_gemini.md) and complete Steps 4 and 5 (optional sandbox data and Day-0 smoke test).
