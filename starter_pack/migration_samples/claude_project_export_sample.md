**Note:** Synthetic workshop data for training use only.

# Exported Claude Project: Q4 Regional Variance Review

## 1. Project name and description
- **Project name:** Q4 Regional Variance Review (Synthetic)
- **Description:** Executive variance tracking, escalation tracking, and board-ready recovery planning across Cymbal Retail's five regional territories.

## 2. Project custom instructions
- Always compute variance dollars (`Actual - Target`) and variance percentages (`(Actual - Target) / Target * 100`) to two decimal places before summarizing.
- Flag any territory missing target by more than 10% in **bold** and attach an owner and target mitigation date.
- Use the Claude Google Drive integration to pull the latest Q4 priorities file, then create an unsent executive summary email draft (never send automatically).
- Keep executive summaries to three bullets maximum preceded by a compact table.

## 3. Key standing decisions
- Central Enterprise (-17.89%, -$68,000.00 variance) is the top Q4 recovery priority.
- All external customer communications follow the Customer Escalation and SLA Policy (Priority 1 initial response in 15 minutes; Priority 2 in two hours).

## 4. Referenced Project files (store in Drive, OneDrive, or attach during lab)
- `starter_pack/variance_sample.xlsx` (or `variance_sample.csv`): Five-region Q4 revenue target versus actual figures.
- `starter_pack/q4_operational_priorities_plan.pdf`: Quarterly operational priorities and executive sign-off criteria.
- `starter_pack/customer_escalation_sla_policy.pdf` (or `migration_samples/customer_escalation_sla_policy.md`): Mandatory SLA escalation tiers and guardrails.
