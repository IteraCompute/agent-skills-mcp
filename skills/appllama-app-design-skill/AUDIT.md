# Security & Quality Audit — Appllama App Design Skill

- **Upstream**: `Appllama/appllama-skills` (`skills/appllama-app-design-skill`)
- **Pinned Commit**: `7682d2c38224e35366029dfac57e22d64d17f9f8`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`40,926` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `appllama-app-design-skill`

- **Verdict:** `PASS`
- **Pinned Commit:** `7682d2c38224e35366029dfac57e22d64d17f9f8`
- **Upstream:** `Appllama/appllama-skills` (`skills/appllama-app-design-skill`, MIT)
- **Inspected Files:** `SKILL.md`, `references/simulator-loop.md`, and repo `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains strictly Markdown guidance and checklists (`SKILL.md` plus 5 reference guides covering native controls, Reanimated motion, performance profiling, image assets, and iOS/Android simulator verification). No executable scripts, no hidden instructions, and no credential access.
- **Permissions & Env Vars:** None required. Works completely standalone for Expo / React Native engineering, and optionally pairs with the remote Appllama MCP (`https://mcp.appllama.io/mcp`, commercial Pro subscription) and sibling `appllama-usage` skill if connected by the user.
- **Caveats:** Simulator loop instructions expect local iOS Simulator (`xcrun simctl`) or Android Emulator tooling when verifying live builds.
