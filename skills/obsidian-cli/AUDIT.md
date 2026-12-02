# Security & Quality Audit — Obsidian CLI

- **Upstream**: `obsidianmd/obsidian-skills` (`plugins/obsidian/skills/obsidian-cli`)
- **Pinned Commit**: `9c9560a870fd490b0e1a847f2c8401a50e2d931d`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`6,553` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `9c9560a870fd490b0e1a847f2c8401a50e2d931d` (`obsidianmd/obsidian-skills`, MIT)

### Inspected Files
- `SKILL.md` (141 lines)

### Findings & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content review:** Pure documentation for the official `obsidian` CLI bundled with the Obsidian desktop installer. Explicitly warns agents NOT to install the unrelated `obsidian-cli` npm package, recommends quoting arguments and writing large/backslash-containing notes directly to files, and advises preferring structured commands (`create`, `append`, `rename`, `move`) over `obsidian eval`. No hidden instructions or credential exfiltration.
- **Required permissions / env vars:** Shell execution and access to a running Obsidian desktop instance (local IPC socket); no environment variables required.
- **Caveats:** `obsidian eval` executes JavaScript inside the Obsidian app context and `delete permanent` permanently removes files—agents should only use those when explicitly requested.
