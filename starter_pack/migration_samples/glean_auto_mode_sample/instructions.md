**Note:** Synthetic workshop data for training use only (simplified illustrative Glean Auto mode instructions).

# QBR account briefing builder instructions

## Inputs
- Confirm `[[account_name]]` (required) and `[[quarter]]` (defaults to `Q4`). If `[[account_name]]` is missing, ask the user once before starting.

## Process
1. Use `company_search` and `read_document` across approved workspace apps and the `Customer Playbooks` collection to gather the latest quarterly priorities document, recent customer emails, open escalations, and upcoming leadership meeting notes for `[[account_name]]`.
2. Build a concise Quarterly Business Review (QBR) Executive Briefing with:
   - A Key Performance Indicator (KPI) and Risk Summary table at the top (highlighting any metric or timeline slipping more than 10% in **bold**).
   - Top three executive takeaways (three bullets maximum).
   - Open escalations with owner, target resolution date, and service-level agreement (SLA) status.
   - Three stakeholder questions to resolve during the QBR.
3. Save the briefing as an editable document using `document_create` and draft a short summary email to the user's manager (or `vp-ops@example.com` for workshop training) using `email_draft_create`. Never send the email automatically.
