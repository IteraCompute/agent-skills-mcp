# Security & Quality Audit — EAS Observe

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-observe`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `monitoring-observability`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `7` (`89,156` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `eas-observe`

- **Verdict:** `PASS`
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/setup.md`, `references/queries.md`.
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** No prompt injection, secret exfiltration, or suspicious hooks found. Guides instrumentation with `expo-observe` and telemetry queries via `eas observe:*` or Expo MCP `observe_*` tools. Explicitly warns against sending PII in event names/errors, documents `filteredParams` redaction, and requires user consent before sending CLI feedback.
- **Permissions / Env Vars:** Requires Expo account authentication (`eas login` or MCP login) and EAS project linkage (`extra.eas.projectId`); paid EAS tier required for full Observe querying features.
- **Caveats:** Uses `npx --yes eas-cli@latest` and `npx --yes @expo/agent-cli@latest`; automatic startup network rollup captures slowest request hostnames unless accounted for in privacy reviews.
