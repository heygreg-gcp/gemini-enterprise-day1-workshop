# Synthetic migration practice samples

**Note:** Every file in this folder contains 100% synthetic training data for **Cymbal Retail** (no real customer records or live credentials). Use these samples during **Day 2B: Migrate from Claude**, **Day 2C: Migrate from Glean**, and **Day 2D: Migrate from ChatGPT Enterprise and Microsoft 365 Copilot** when attendees do not have a live legacy account.

## How to open sample files on Windows or Mac

If opening a `.md`, `.yaml`, `.json`, or `.html` file prompts you to choose an app—or if you want to copy text from an `.html` file without opening it as a web page:

* **Windows:** Open the context menu on the file, select **Open with**, and choose **Notepad** (then press `Ctrl+A` and `Ctrl+C` to copy). **Do not open `.html` files directly in a web browser**, and **do not unzip `.zip` archives** (on Windows, never select **Extract All** before uploading a `.zip` Skill to Gemini).
* **Mac:** Open the context menu on the file, select **Open With**, and choose **TextEdit** (then press `Cmd+A` and `Cmd+C` to copy). Keep `.zip` files compressed when uploading them into Gemini.

## Files in this folder

Use the table below to find the right practice file for each Day 2 exercise:

| File | Used in | What it practices |
| :--- | :--- | :--- |
| `claude_exported_memories_sample.md` | Day 2B Step 1 | Memory curation and scrubbing a synthetic decoy credential, stale 2024 note, and misplaced checklist |
| `claude_project_export_sample.md` | Day 2B Step 2 | Recreating a Claude Project in Gemini Projects and updating outdated connector names |
| `claude_custom_skill_sample.zip` and `claude_custom_skill_sample/SKILL.md` | Day 2B Step 3 | Uploading a `.zip` Skill (or creating manually from `SKILL.md`) following `agentskills.io` |
| `claude_plugin_sample.zip` and `claude_plugin_sample/` | Day 2B Plugin drill | Unbundling `.claude-plugin/plugin.json`, `skills/q4-escalation-brief/SKILL.md`, `.mcp.json`, and `hooks/hooks.json` |
| `claude_artifact_sample.html` | Day 2B Step 4 | Converting an interactive HTML artifact into a styled Gemini Canvas web app |
| `claude_scheduled_task_sample.md` | Day 2B Step 5 | Recreating a recurring Monday schedule prompt in Gemini **Scheduled** |
| `glean_auto_mode_sample.zip` (`spec.yaml` and `instructions.md`) | Day 2C Exercise 1 | Converting a Glean Auto mode agent export into an active Gemini Skill |
| `glean_workflow_sample.json` | Day 2C Exercise 2 | Converting a Glean Workflow mode export (input form, branch, redacted email and URL, and an external API step for IT review) |
| `customer_escalation_sla_policy.md` | Day 2C Exercise 2 and 3 | Plain-text twin of `starter_pack/customer_escalation_sla_policy.pdf` for copy-paste or OneDrive use |
| `chatgpt_custom_gpt_sample.md` | Day 2D Exercise 1 | Scrubbing exported ChatGPT Memory and converting a Custom GPT or Plugin into a Gemini Skill |
| `m365_copilot_declarative_agent_sample.json` | Day 2D Exercise 2 | Converting a Microsoft 365 Copilot agent export file (`declarativeAgent.json`) into a Gemini Skill and Admin follow-up table |
