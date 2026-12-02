# Security & Quality Audit — Expo Data Fetching

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-data-fetching`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`26,340` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`expo-data-fetching`)

- **Verdict**: `PASS`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/expo-router-loaders.md`, `references/offline-and-cancellation.md`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). Pure instructional skill with no executable scripts and no security red lines triggered.
- **Permissions & Environment**: Documentation-only skill; promotes `expo-secure-store` for token storage and explicitly warns against placing secrets in `EXPO_PUBLIC_` client environment variables.
- **Caveats**: Optional `agent-cli feedback` section requires user confirmation before reporting and prohibits sending secrets or personal data.
