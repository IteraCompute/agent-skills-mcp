# Security & Quality Audit — Animate Expo (React Native Motion)

- **Upstream**: `emilkowalski/skills` (`skills/animate-expo`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`35,649` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `animate-expo` (`emilkowalski/skills`, `skills/animate-expo`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `RECIPES.md`
- Total: 2 Markdown files (`35,649` bytes; zero executable scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Pure mobile engineering guidance and recipes for React Native and Expo (`react-native-reanimated`, `react-native-worklets`, `react-native-gesture-handler`, `expo-router`, `expo-haptics`, `react-native-keyboard-controller`). No prompt injection, secret access, or unpinned remote execution.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None.
- **Caveats**: Uses `npx expo install` in setup examples for SDK-matched React Native packages (`react-native-reanimated`, `react-native-worklets`, `react-native-gesture-handler`, `expo-haptics`); documents Reanimated 4 New Architecture requirements and Gesture Handler v2/v3 differences.
