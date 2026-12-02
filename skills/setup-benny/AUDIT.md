# Security & Quality Audit — Setup Benny

- **Upstream**: `backnotprop/pstack` (`automations/benny/skills/setup-benny`)
- **Pinned Commit**: `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`14,249` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **Inspected Files:** `SKILL.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (clean).
- **Required Permissions & Env Vars:** Requires write access to target repository `.cursor/settings.json` and `.cursor/automations/benny/`, Slack/tracker/repository integration discovery via Cursor's built-in `/automate` skill, and optional `BENNY_SLACK_BOT_TOKEN` stored in a secret manager or environment variable (explicitly forbidden in YAML/prompts).
- **Security & Caveats:** No malicious instructions, secret leaks, or unsafe execution. Prohibits calling undocumented automation backends or Cursor protocol deep links, and gates activation on a 7-point thread-safety check. **Note:** Designed as a dormant installer within `backnotprop/pstack` (`disable-model-invocation: true`) that references relative pack files (`../../FOR_AGENTS.md`, `../../templates/configuration.example.yaml`, sibling skills) outside this subdirectory.
