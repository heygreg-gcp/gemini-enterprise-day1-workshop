**Note:** Synthetic workshop data for training use only. Plain-text companion to `starter_pack/customer_escalation_sla_policy.pdf`.

# Customer escalation and Service Level Agreement (SLA) policy

**Owner:** Customer Operations and Legal | **Version:** 2.1 | **Classification:** Synthetic sample

## Purpose and scope

This synthetic policy defines response timelines, escalation owners, and communication rules for customer incidents across Cymbal Retail Operations. Every automated summary or draft email referencing an incident must cite the matching priority tier below and pause for human approval before external delivery.

## Service Level Agreement (SLA) escalation matrix

| Severity tier | Initial response | Update cadence | Escalation owner | Target resolution |
| :--- | :--- | :--- | :--- | :--- |
| **Priority 1 (Critical outage)** | In 15 minutes | Every 30 minutes | On-call VP of Operations | In four hours |
| **Priority 2 (Major degradation)** | In two hours | Every four hours | Regional Operations Director | In one business day (eight business hours) |
| **Priority 3 (Standard issue)** | In four business hours | Daily at 9 AM EST | Account Operations Lead | Three business days |
| **Priority 4 (General request)** | In one business day | On status change | Support Operations Queue | Five business days |

## Mandatory escalation guardrails

* **Executive notification:** Notify the VP of Operations immediately when any Priority 1 or Priority 2 ticket affects an Enterprise account with over $250,000 in quarterly revenue.
* **Draft-first communications:** Never send external customer updates automatically; stage every message as an unsent draft for review by the Account Operations Lead.
* **Post-incident review:** Complete a written root-cause summary in five business days for every Priority 1 event.
