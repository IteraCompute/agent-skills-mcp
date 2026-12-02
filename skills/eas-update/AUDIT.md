# Security & Quality Audit — EAS Update

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-update`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`11,234` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `eas-update`

- **Verdict:** `PASS`
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml` (all 2 files in staged directory).
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** Clean instruction-only skill with no prompt injection, secret exfiltration, or obfuscated execution. Enforces explicit target/channel/environment verification before publishing OTA updates, prohibits bypassing compatibility safeguards, and requires explicit user approval before publishing to production.
- **Permissions / Env Vars:** Scopes `allowed-tools` to `npx *eas-cli@*` and `npx --yes @expo/agent-cli@latest *`; requires Expo authentication (`eas login` or `EXPO_TOKEN`) for remote channel/update actions.
- **Caveats:** Invokes `@latest` CLI packages dynamically; OTA publishing and delivery consume EAS plan allowances and affect installed app bundles.
