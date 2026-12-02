# Security & Quality Audit — Expo Router

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-router`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`52,305` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `expo-router`

- **Verdict**: `PASS`
- **Upstream / Commit**: `expo/skills` (`plugins/expo/skills/expo-router`) @ `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml` (plus verified file manifest covering 6 reference docs: `route-structure.md`, `tabs.md`, `toolbar-and-headers.md`, `form-sheet.md`, `search.md`, `zoom-transitions.md`).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Behavior & Permissions**: Documentation-only skill covering Expo Router file-based routes, native `Stack`, `NativeTabs`, `Link` previews/context menus, modals, form sheets, and search bars. No executable scripts, no external data collection, and no required secrets/env vars.
- **Caveats**: Targets recent Expo SDK conventions (including SDK 56+ import paths like `expo-router/react-navigation`); includes optional user-approved feedback instructions.
