# Security & Quality Audit — Expo UI

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-ui`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `7` (`32,632` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `expo-ui`

- **Verdict**: `PASS`
- **Upstream / Commit**: `expo/skills` (`plugins/expo/skills/expo-ui`) @ `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/universal.md`, `scripts/list-components.js` (plus verified manifest for `drop-in-replacements.md`, `jetpack-compose.md`, `swift-ui.md`).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Behavior & Permissions**: Guides native UI implementation using `@expo/ui` (universal components, SwiftUI, Jetpack Compose, and community drop-in replacements). Inspected `scripts/list-components.js` in full: it strictly reads local `<project-path>/node_modules/@expo/ui/package.json` and `.d.ts` files to print exported component/modifier names to stdout, with no network calls, file writes, or environment variable access.
- **Caveats**: `allowed-tools` scopes bash usage to `node *expo-ui/scripts/list-components.js *` and `npx --yes @expo/agent-cli@latest *`. Universal layer targets Expo SDK 56+.
