# Security & Quality Audit — Skill Builder

- **Upstream**: `yusufkaraaslan/Skill_Seekers` (`distribution/claude-plugin/skills/skill-builder`)
- **Pinned Commit**: `4aed91194d309e0323d5a5904f09a3ef0a3bf07e`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`4,538` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Report: `skill-builder`

- **Verdict:** `PASS_WITH_NOTES`
- **Upstream:** `yusufkaraaslan/Skill_Seekers` (`distribution/claude-plugin/skills/skill-builder`, `pinned_commit`: `4aed91194d309e0323d5a5904f09a3ef0a3bf07e`, MIT)
- **Inspected Files:** `SKILL.md`
- **Preflight Findings:** `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (none).
- **Security & Quality Review:** Pure Markdown skill (`SKILL.md`, 91 lines) containing workflow guidance for detecting source types and calling Skill Seekers MCP tools (`scrape_docs`, `scrape_github`, `scrape_pdf`, `scrape_video`, `scrape_codebase`, `package_skill`, `export_to_*`) or the CLI fallback. Contains no prompt injection, obfuscated code, or credential exfiltration.
- **Permissions / Env Vars:** Requires `skill-seekers[mcp]` installed via `pip` and the `skill-seekers` MCP server connected (or shell access for the `skill-seekers` CLI fallback). No explicit env vars listed in `SKILL.md`.
- **Caveats:** Recommends unpinned `pip install "skill-seekers[mcp]"` / `pip install skill-seekers`. Also note that `skills/skill-seekers` in the same repo is a shorter variant sharing the exact same `name: skill-builder` frontmatter.
