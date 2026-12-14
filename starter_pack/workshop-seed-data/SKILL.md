---
name: workshop-seed-data
description: Populate a synthetic Gemini Workshop Sandbox folder with four realistic corporate documents and sample emails for Day 1 hands-on exercises.
---

# Workshop seed data generator

When invoked, execute the following steps:
1. Create a folder named `Gemini Workshop Sandbox` in the user's connected cloud storage (Google Drive, OneDrive, or an authorized SharePoint pilot library; if no cloud storage connector is enabled, generate downloadable files directly).
2. Create four realistic synthetic business files inside that folder:
   - `Q4_Operational_Priorities_Plan.docx` (three goals, owners, target dates, and two budget constraints)
   - `Customer_Escalation_SLA_Policy.docx` (Priority 1, Priority 2, and Priority 3 escalation rules and response windows)
   - `Weekly_Leadership_Sync_Agenda_Next_Seven_Days.docx` (four agenda topics, decision owners, and three open blockers)
   - `Regional_Performance_Summary.csv` (five regions with synthetic target revenue, actual revenue, and owner email addresses using `@example.com`)
3. Never use real customer or employee data—mark every file clearly at the top as `Synthetic workshop data: for training use only`.
4. Return a summary table listing every file created and its location.
