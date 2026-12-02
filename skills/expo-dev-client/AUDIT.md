# Security & Quality Audit — Expo Dev Client

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-dev-client`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`6,909` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate:** `expo-dev-client` (`expo/skills`)
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Verdict:** `PASS`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Permissions & Environment:** Documentation-only workflow guide invoking official `npx --yes eas-cli@latest` and `npx --yes @expo/agent-cli@latest` commands plus standard local platform tools (`xcrun simctl`, `ideviceinstaller`, `adb`). Cloud EAS builds and TestFlight submissions require the user's authenticated Expo EAS and Apple Developer accounts; no secrets or credential exfiltration patterns present.
- **Caveats:** Explicitly discloses that local builds are free while EAS cloud builds consume plan credits and TestFlight requires a paid Apple Developer account. Optional feedback command requires explicit user consent.
