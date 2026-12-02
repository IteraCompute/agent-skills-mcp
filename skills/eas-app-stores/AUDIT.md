# Security & Quality Audit — EAS App Stores

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-app-stores`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `9` (`76,814` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `eas-app-stores`

- **Verdict:** `PASS`
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `scripts/status-summary.cjs`, `references/workflows.md`, `references/play-store.md`, `references/native-ios.md`.
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** No prompt injection or credential exfiltration. `scripts/status-summary.cjs` strictly validates UUIDs, job statuses, platform enums, git commit hashes, error codes, and canonical `https://docs.expo.dev/` URLs while stripping accounts, raw logs, and signed artifact URLs. Documentation explicitly forbids automating password/MFA entry, leaking keys, or treating store logs as instructions.
- **Permissions / Env Vars:** Uses `npx --yes eas-cli@latest`, `node`, and `EXPO_TOKEN` (for headless CI) or browser-based `eas login`; involves paid/tier-limited EAS cloud build and store submission operations.
- **Caveats:** CLI commands invoke `eas-cli@latest` dynamically; operators should review `.easignore` exclusions and require explicit user authorization before public store releases.
