# Security & Quality Audit — Expo Animation

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-animation`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`37,944` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`expo-animation`)

- **Verdict**: `PASS`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, MIT)
- **Inspected Files**: `SKILL.md`, `RECIPES.md`, `agents/openai.yaml`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). Contains no executable scripts, no prompt injection, and no secret or network exfiltration patterns.
- **Permissions & Environment**: No special `allowed-tools` requested. Provides guidance and code recipes using `react-native-reanimated`, `react-native-worklets`, `react-native-gesture-handler`, `expo-router`, and `expo-haptics` installed via `npx expo install`.
- **Caveats**: Optional feedback reporting mentions `@expo/agent-cli` but explicitly requires user consent before sending and forbids including secrets or personal data.
