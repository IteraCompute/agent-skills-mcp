# Security & Quality Audit — Expo Web to Native

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-web-to-native`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`34,048` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `expo-web-to-native`

- **Verdict**: `PASS`
- **Upstream / Commit**: `expo/skills` (`plugins/expo/skills/expo-web-to-native`) @ `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/verify-on-device.md`, `references/run-as-goal.md` (plus manifest check for `false-friends.md` and `native-patterns.md`).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Behavior & Permissions**: Orchestrates incremental strangler-fig migration from web React apps (Next.js/Vite/CRA) to Expo native apps using DOM components, `@expo/ui`, and `expo-router`. No executable scripts bundled, no secret exfiltration, and no hidden prompt overrides.
- **Caveats**: `references/verify-on-device.md` instructs asking the user before installing global parity-testing CLIs (`agent-browser`, `@swmansion/argent`) and uses local iOS `simctl` / Android `adb` commands to inspect running simulator/emulator screens.
