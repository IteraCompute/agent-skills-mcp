# Security & Quality Audit — Knap

- **Upstream**: `obsidianmd/obsidian-skills` (`plugins/obsidian/skills/knap`)
- **Pinned Commit**: `9c9560a870fd490b0e1a847f2c8401a50e2d931d`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`4,210` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `9c9560a870fd490b0e1a847f2c8401a50e2d931d` (`obsidianmd/obsidian-skills`, MIT)

### Inspected Files
- `SKILL.md` (102 lines)

### Findings & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content review:** Pure documentation for the `knap` CLI (`knap render`, `knap validate`, `knap batch`, and piping from `defuddle`). Includes clear guardrails against claiming output when the CLI fails or is absent. No bundled scripts, no obfuscated loaders, and no prompt injection or credential harvesting.
- **Required permissions / env vars:** Shell execution and local file read/write access for templates, JSON/CSV inputs, and rendered Markdown files; requires Node.js >= 20 and the `knap` CLI if invoked. No environment variables required.
- **Caveats:** Mentions installing `knap` via `npm install -g knap` or `npx knap` without a pinned version if not already installed; review package source before installing.
