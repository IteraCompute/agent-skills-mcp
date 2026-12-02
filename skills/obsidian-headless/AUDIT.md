# Security & Quality Audit — Obsidian Headless

- **Upstream**: `obsidianmd/obsidian-skills` (`plugins/obsidian/skills/obsidian-headless`)
- **Pinned Commit**: `9c9560a870fd490b0e1a847f2c8401a50e2d931d`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`4,689` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `9c9560a870fd490b0e1a847f2c8401a50e2d931d` (`obsidianmd/obsidian-skills`, MIT)

### Inspected Files
- `SKILL.md` (79 lines)

### Findings & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content review:** Pure documentation for `ob` (Obsidian Headless open beta) covering Sync and Publish commands. Demonstrates strong security hygiene: explicitly instructs the agent NOT to ask for user passwords or pass `--password` on the command line, directs users to run `ob login` and enter E2EE passwords interactively, recommends vault backups before initial sync, and requires `--dry-run` / confirmation before destructive sync modes or publishing. No bundled scripts or prompt injection.
- **Required permissions / env vars:** Shell execution, local vault filesystem access, Node.js >= 22, and an active Obsidian Sync or Publish subscription; no environment variables required.
- **Caveats:** Open-beta tool (`npm install -g obsidian-headless` if missing); avoid running desktop Sync and Headless Sync concurrently on the same vault.
