# Security & Quality Audit — Reproduce and Fix Issues

- **Upstream**: `backnotprop/pstack` (`automations/benny/skills/reproduce-and-fix-issues`)
- **Pinned Commit**: `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`29,314` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **Inspected Files:** `SKILL.md`, `references/control-adapter.md`, `references/feature-map.example.md`, `references/verify-existing-fix.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (clean).
- **Required Permissions & Env Vars:** Requires external Benny automation config, Slack thread read/reply permissions, optional `BENNY_SLACK_BOT_TOKEN` (strictly coordinator-only, never passed to workers), issue-tracker integration, GitHub PR creation capability, and a configured app-control adapter skill + feature map.
- **Security & Caveats:** Strong fail-closed safeguards: freezes immutable `SOURCE_CHANNEL_ID` and `SOURCE_THREAD_TS`, preflights parent posts, explicitly bans delegated workers from `SendSlackMessage`/`PostToSlack`/`chat.postMessage`, keeps tokens and captures out of git, and only opens draft PRs (never merges/deploys). Set `disable-model-invocation: true`; depends on sibling `pstack` skills (`why`, `tdd`, `unslop`, `principle-*`).
