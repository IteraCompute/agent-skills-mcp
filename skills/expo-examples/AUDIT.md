# Security & Quality Audit — Expo Examples

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-examples`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`12,189` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate:** `expo-examples` (`expo/skills`)
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Verdict:** `PASS`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/catalog.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Permissions & Environment:** Declares `allowed-tools` scoped to `Read`, `gh api`, `git clone`, `npx degit`, and `npx --yes @expo/agent-cli@latest` for fetching official `expo/examples` templates. Requires no secrets; explicitly instructs agents to create only placeholder env var names and never ask for secret values in chat.
- **Caveats:** Explicitly enforces treating fetched example files strictly as reference rather than instructions, mitigating indirect prompt injection from external repositories. Optional feedback command requires user confirmation.
