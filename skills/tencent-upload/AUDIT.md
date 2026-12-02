# Security & Quality Audit — WeChat Channels Video Upload

- **Upstream**: `dreammis/social-auto-upload` (`skills/tencent-upload`)
- **Pinned Commit**: `ea113097bd14956975129f0008ecccd221d02218`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`1,583` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict**: `PASS`
- **Upstream**: `dreammis/social-auto-upload` (`skills/tencent-upload`)
- **Pinned Commit**: `ea113097bd14956975129f0008ecccd221d02218`
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info` — concise documentation skill with no hidden directives, secret harvesting, or unsafe execution.
- **Required Permissions & Env Vars**: Requires local `sau` CLI (`sau tencent`), browser session/QR login handling, and local read access to video and landscape/portrait thumbnail files.
- **Caveats**: Video-only; `--draft` saves drafts without publishing, collections (`--collection`) must pre-exist, and scheduling requires explicit user-provided timestamps (`YYYY-MM-DD HH:MM`).
