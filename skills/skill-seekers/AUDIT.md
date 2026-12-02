# Security & Quality Audit — Skill Seekers

- **Upstream**: `yusufkaraaslan/Skill_Seekers` (`skills/skill-seekers`)
- **Pinned Commit**: `4aed91194d309e0323d5a5904f09a3ef0a3bf07e`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`3,142` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Report: `skill-seekers`

- **Verdict:** `PASS_WITH_NOTES`
- **Upstream:** `yusufkaraaslan/Skill_Seekers` (`skills/skill-seekers`, `pinned_commit`: `4aed91194d309e0323d5a5904f09a3ef0a3bf07e`, MIT)
- **Inspected Files:** `SKILL.md`
- **Preflight Findings:** `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (none).
- **Security & Quality Review:** Pure Markdown skill (`SKILL.md`, 69 lines) with frontmatter `name: skill-builder`. Instructs the agent how to detect input sources and invoke Skill Seekers MCP tools (`scrape_docs`, `scrape_github`, `enhance_skill`, `package_skill`, `export_to_*`). No prompt injection, scripts, or secret-access instructions found.
- **Permissions / Env Vars:** Assumes the Skill Seekers MCP server is already connected (`40 tools`); no env vars declared in `SKILL.md`.
- **Caveats:** Functionally overlaps with `distribution/claude-plugin/skills/skill-builder` (which shares `name: skill-builder` in frontmatter) and omits the `Prerequisites` setup instructions and `CLI Fallback` present in the plugin variant.
