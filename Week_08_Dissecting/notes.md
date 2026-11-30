# Week 08 notes

## Task 3 — `AGENTS.md`

I asked Pi Coding Agent in a normal prompt to inspect the whole repository and create a short root [`AGENTS.md`](../AGENTS.md) explaining the coursework layout and where to find assignments. It inspected the directory structure and wrote the file. No `/init` command was needed: Pi Coding Agent automatically loads `AGENTS.md` from the working directory and its parent directories.

## Task 4 — Profile alternatives

Pi Coding Agent 1.6.1 has no built-in selector for named profiles. I can use `.pi/settings.json` for repository-specific defaults or `/settings` in the TUI for general preferences. `/model` and `/thinking` change the active session. Switchable named presets are available through an optional extension, which I did not install.

## Task 6 — Subagent alternatives

Pi Coding Agent 1.6.1 does not include a built-in subagent launcher. My setup has no subagent extension enabled, so I did not run a subagent. An optional extension can add automatic delegation. Without it, I can start a separate Pi Coding Agent session and pass the task and result between sessions manually, though that isn’t automatic delegation.

## Task 9 — Configuration files

The Pi Coding Agent changes for this exercise are repository-local. The files below are submitted in their active locations; my personal global configuration and credentials are not included.

| Task | File | Purpose |
|---|---|---|
| 1 | [`.pi/APPEND_SYSTEM.md`](../.pi/APPEND_SYSTEM.md) | Adds the Jujutsu instructions to the default system prompt. |
| 2 | [`.pi/prompts/week08-check.md`](../.pi/prompts/week08-check.md) | Defines the `/week08-check` slash command. |
| 3, 8 | [`AGENTS.md`](../AGENTS.md) | Gives the repository layout and the draft rule. |
| 4 | [`.pi/settings.json`](../.pi/settings.json) | Sets a repository-specific thinking default, not a named profile. |
| 5 | [`.pi/skills/lab-report-check/SKILL.md`](../.pi/skills/lab-report-check/SKILL.md) | Defines the report-checking skill. |
| 7 | [`.pi/mcp.json`](../.pi/mcp.json) | Registers the local [coursework MCP server](mcp/server.py). |
