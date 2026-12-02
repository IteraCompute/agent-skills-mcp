# Security & Quality Audit — EAS Update Insights

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-update-insights`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `4` (`18,918` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`eas-update-insights`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/channel-insights-schema.md`, `references/update-insights-schema.md`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). No prompt injection, credential exfiltration, or obfuscated payloads found.
- **Permissions & Environment**: `allowed-tools` permits `Bash(npx --yes eas-cli@latest *)` and `Bash(npx --yes @expo/agent-cli@latest *)`. Requires an authenticated EAS CLI session (`eas-cli login`) and an Expo project directory (`app.json`) for `channel:insights`.
- **Caveats**: Invokes official Expo CLIs via unpinned `@latest` tags with `npx --yes`; queries EAS Update, a paid Expo service with free-tier limits; optional `agent-cli feedback` command requires explicit user confirmation and excludes secrets/PII.
