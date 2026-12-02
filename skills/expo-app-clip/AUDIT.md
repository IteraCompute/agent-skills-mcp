# Security & Quality Audit — Expo App Clip

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-app-clip`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`13,099` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`expo-app-clip`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, repo MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/native-module.md`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). No executable scripts bundled; Swift and TypeScript reference snippets are standard StoreKit `SKOverlay` App Clip detection code.
- **Permissions & Environment**: Requires an Apple Developer Program account, App Store Connect access, HTTPS domain hosting for the `apple-app-site-association` (AASA) file, and EAS credentials for builds/metadata.
- **Caveats**: Guides users to run third-party/community Bun CLIs (`bun create target clip`, `bunx setup-safari`, `bunx testflight`) alongside unpinned `npx --yes @expo/agent-cli@latest` and `eas-cli@latest`; `SKILL.md` frontmatter omits an explicit `license` field (covered by repo MIT license).
