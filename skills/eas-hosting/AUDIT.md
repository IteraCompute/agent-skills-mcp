# Security & Quality Audit — EAS Hosting

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-hosting`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`12,642` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `eas-hosting`

- **Verdict:** `PASS`
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml` (all 2 files in staged directory).
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** Clean instruction-only skill with no hidden prompts, exfiltration, or unsafe loaders. Explicitly instructs never to expose API keys or secrets in client bundles, to keep `.env` uncommitted, and to validate/sanitize inputs in Expo Router `+api.ts` handlers running on Cloudflare Workers.
- **Permissions / Env Vars:** Requires Expo CLI / EAS CLI authentication (`eas login` or `EXPO_TOKEN`) for deploying previews/production bundles and managing server environment secrets via `eas env:create`.
- **Caveats:** Uses `npx --yes eas-cli@latest`; EAS Hosting production usage consumes EAS plan request/bandwidth allowances.
