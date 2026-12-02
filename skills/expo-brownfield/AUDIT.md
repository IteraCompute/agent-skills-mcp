# Security & Quality Audit — Expo Brownfield

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-brownfield`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`83,661` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`expo-brownfield`)

- **Verdict**: `PASS`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, repo MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `references/comparison.md`, `references/version-compatibility.md`, `references/brownfield-isolated.md`, `references/brownfield-integrated.md`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). No executable scripts, no prompt injection, and no credential exfiltration detected.
- **Permissions & Environment**: Documentation-only skill; references Node.js (LTS), Xcode/CocoaPods, Android Gradle, and `npx --yes @expo/agent-cli@latest install` for dependency alignment.
- **Caveats**: Optional `agent-cli feedback` instructions require explicit user approval before sending and prohibit including secrets or personal data.
