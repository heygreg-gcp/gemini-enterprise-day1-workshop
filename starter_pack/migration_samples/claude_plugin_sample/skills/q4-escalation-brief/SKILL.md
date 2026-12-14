---
name: q4-escalation-brief
description: Builds a concise Cymbal Retail escalation brief from quarterly operations notes and flags SLA breaches over 75%. Use for weekly commercial operations reviews; do not use for legal notices or external customer emails.
allowed-tools: Read, Grep, WebFetch
model: claude-sonnet-4-5
---

# Q4 escalation brief (synthetic Claude Plugin skill)

## Instructions
1. Read the quarterly operational priorities plan from `/mnt/skills/cymbal-ops-plugin/references/q4_priorities.md` (or ask the user to attach or point to the approved Google Drive or OneDrive document).
2. Summarize active regional escalations in a compact table first with columns: Account, Priority, Elapsed SLA %, Status, and Owner.
3. Bold any SLA elapsed percentage at or above **75.00%** and format all dollar amounts in USD with two decimal places.
4. Keep the executive summary to three bullets maximum.
5. **Phase 2 approval pause:** Present the proposed internal brief and any draft manager message for explicit human approval before saving a file or creating an email draft. Never send external emails automatically.
