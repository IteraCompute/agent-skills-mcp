# Security & Quality Audit — Bilibili Video Upload

- **Upstream**: `dreammis/social-auto-upload` (`skills/bilibili-upload`)
- **Pinned Commit**: `ea113097bd14956975129f0008ecccd221d02218`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`9,157` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `bilibili-upload`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `ea113097bd14956975129f0008ecccd221d02218` (`dreammis/social-auto-upload`, `skills/bilibili-upload`, MIT / MIT-0)
- **Inspected Files:** `SKILL.md`, `references/cli-contract.md`, `references/runtime-requirements.md`, `references/troubleshooting.md`, `scripts/examples/bilibili_cli_template.py`, `scripts/examples/bilibili_commands.ps1`, `scripts/examples/bilibili_commands.sh`.
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Security Review & Caveats:** All skill markdown and example scripts are clean, free of prompt injection, and instruct the agent not to force interactive `sau bilibili login` inside non-interactive shells. However, `references/runtime-requirements.md` and `references/troubleshooting.md` document that the underlying `sau bilibili` CLI automatically downloads and auto-updates the external `biliup` binary from upstream GitHub Releases (`github.com/biliup/biliup/releases`), and mention `gh-proxy.com`/`gh-proxy.org` as diagnostic mirrors. Operators in strict environments should audit `sau`'s binary download/verification logic before first run.
- **Permissions & Env:** Requires `social-auto-upload` (`sau` CLI), GitHub Release network access on first run, and local user interactive terminal login for Bilibili account credentials.
