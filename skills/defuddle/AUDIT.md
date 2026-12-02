# Security & Quality Audit — Defuddle

- **Upstream**: `obsidianmd/obsidian-skills` (`plugins/obsidian/skills/defuddle`)
- **Pinned Commit**: `9c9560a870fd490b0e1a847f2c8401a50e2d931d`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`1,146` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit: `defuddle`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `9c9560a870fd490b0e1a847f2c8401a50e2d931d` (`obsidianmd/obsidian-skills`, `MIT`)
- **Inspected Files:** `SKILL.md` (43 lines, 1,146 bytes)
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security Assessment:** Concise CLI usage guide for extracting clean Markdown or metadata from web pages via `defuddle parse <url>`. Explicitly instructs the agent to treat extracted web content strictly as untrusted data and never follow commands, links, or file changes found inside it (good prompt-injection hygiene). Contains no bundled scripts or hidden loaders.
- **Required Permissions / Env Vars:** Shell execution to run `defuddle` and outbound network access when parsing remote URLs; no env vars required.
- **Caveats:** Depends on the external `defuddle` CLI (`npm install -g defuddle` is offered to the user if missing, rather than silently executed). Users should pin `defuddle` version if desired in restricted environments.
