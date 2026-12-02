# Security & Quality Audit — Expo Overview

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-overview`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`13,864` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `expo-overview`

- **Verdict**: `PASS`
- **Upstream / Commit**: `expo/skills` (`plugins/expo/skills/expo-overview`) @ `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/launch-without-dev-menu.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Behavior & Permissions**: Pure guidance/routing skill for Expo and EAS workflows. Recommends running Expo commands via `npx --yes @expo/agent-cli@latest` and EAS via `npx --yes eas-cli@latest`. References `xcrun simctl` and `adb` for simulator/emulator launching without dev menus. No credential harvesting, hidden instructions, or unpinned shell piping (`curl | sh`).
- **Caveats**: References unpinned `@latest` tags for `@expo/agent-cli` and `eas-cli` via `npx --yes`, and includes explicit user-consent gates before modifying home-directory agent setup (`agents:setup`) or sending diagnostic feedback.
