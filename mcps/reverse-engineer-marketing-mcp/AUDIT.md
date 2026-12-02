# Security & Quality Audit — Reverse Engineer Marketing MCP

- **Upstream**: `dansugc/reverse-engineer-marketing` (`.`)
- **Pinned Commit**: `5b78198b2578997412853ab0858b10670fa74984`
- **License**: `MIT`
- **Category**: `marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `66` (`653,076` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 7`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `5b78198b2578997412853ab0858b10670fa74984`

### Inspected Files
- `package.json` (`0.1.0`), `README.md`, `src/index.ts`, `src/cli.ts`, `src/mcp.ts`, `src/engines.ts`, `src/setup.ts`, `tests/parsers.test.ts`, `skills/reverse-engineer-marketing/SKILL.md`, `harness/system.md`, `harness/guardrails.md`

### Preflight Findings Disposition
- **High (`raw-public-ip-url` in `tests/parsers.test.ts:198`)**: False positive — security unit test asserting `assertPublicUrl()` blocks localhost, RFC1918, and link-local metadata IPs (`169.254.169.254`).
- **Medium (`shell-exec-call` in `src/cli.ts`, `src/engines.ts`, `src/setup.ts`)**: `src/cli.ts` spawns OS browser only in `rem web`/`rem demo`; `src/engines.ts` spawns local `claude`/`codex` CLIs in web/report mode while stripping API keys and regex-validating model flags; `src/setup.ts` only runs interactively on `rem setup`. None execute during `rem mcp`.

### Permissions, Env Vars & Caveats
- Works without API keys for public website/SEO/Wayback/App Store/HN checks; optional `SCRAPECREATORS_API_KEY` (ad libraries/social/founders) and `ANTHROPIC_API_KEY` (`write_report` tool) send requests to external APIs.
- Includes promotional links to `dansugc.com` in README/CLI footer; MCP tool responses in `src/mcp.ts` remain clean and evidence-cited.
