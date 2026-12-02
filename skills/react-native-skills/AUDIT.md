# Security & Quality Audit — React Native & Expo Skills

- **Upstream**: `vercel-labs/agent-skills` (`skills/react-native-skills`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `42` (`165,123` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`, `skills/react-native-skills`)
- **Inspected Files**: `SKILL.md`, `README.md`, `metadata.json`, `AGENTS.md` (header/TOC and rule excerpts), and keyword scan across all 42 files (`rules/*.md`).
- **Preflight Disposition**: 0 findings (`critical: 0, high: 0, medium: 0, info: 0`).
- **Security Review**: Pure Markdown/JSON documentation covering React Native and Expo engineering rules (FlashList virtualization, Reanimated GPU properties, native navigators, Expo config plugins, monorepo setup). Zero executable scripts, no prompt injection, no secret access.
- **Required Permissions / Env**: Read-only documentation context; no runtime permissions or environment variables needed.
- **Caveats**: Repository-level `license_spdx` is `NOASSERTION` (`permissive_for_vendoring: false`) due to missing root `LICENSE` file, while `SKILL.md` frontmatter declares `license: MIT`. Confirm vendoring terms before redistribution.
