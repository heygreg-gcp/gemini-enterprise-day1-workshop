---
name: q4-variance-brief-builder
description: >-
  Builds an executive Q4 regional variance brief and stages an unsent leadership
  email draft using exact two-decimal currency math. Use when asked to summarize
  regional revenue variance, flag territories missing target by more than 10%,
  or draft a Q4 recovery update from spreadsheet figures or pasted metrics. Do
  not use for sales forecasting, contract redlining, or sending emails directly.
---

# Q4 regional variance brief builder (synthetic sample skill)

## Required inputs
- A regional revenue variance spreadsheet (`variance_sample.xlsx` or `variance_sample.csv`) or pasted target and actual revenue figures.
- Optional: quarterly operational priorities notes (`q4_operational_priorities_plan.pdf`).
- If no figures are provided or found in connected files, ask the user once to attach or paste the territory numbers before running.

## Phase 1: Analyze and present (read-only)
1. Compute exact dollar variance (`Actual - Target`) and percentage variance (`(Actual - Target) / Target * 100`) for every territory and the portfolio total using exact decimal arithmetic (never estimate mentally).
2. Present a compact summary table first, formatting all currency in USD with two decimal places and commas (for example, `-$68,000.00`).
3. Highlight any territory missing target by more than 10% in **bold**.
4. Follow the table with three executive takeaways maximum and three concrete recovery actions with suggested owners.

## Phase 2: Human approval gate (mandatory)
Before saving any document or creating an email draft, pause and display:
- Proposed output destination (Google Doc, Word document, or downloadable file) and title.
- Proposed email draft recipient (default: user's manager or `vp-ops@example.com` for workshop training), subject line, and full draft body.
- Wait for the user's explicit approval. Never send an email automatically.

## Phase 3: Execute approved actions only
- Run only the write actions approved in Phase 2 (for example, create an unsent draft in Gmail or Outlook, or save an editable document in Google Drive or OneDrive).
- If no workspace connector is active, deliver the formatted brief and downloadable document directly in chat.
