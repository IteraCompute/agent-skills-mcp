# Security & Quality Audit — Expo Native UI

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-native-ui`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `9` (`58,269` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate:** `expo-native-ui` (`expo/skills`)
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Verdict:** `PASS`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/controls.md`, `references/gradients.md`, `references/icons.md`, `references/media.md`, `references/storage.md`, `references/visual-effects.md`, `references/webgpu-three.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Permissions & Environment:** No executable scripts or undisclosed network calls. Documents official `@expo/agent-cli@latest` workflows (preferring Expo Go before custom builds), `expo-secure-store`/`expo-sqlite` storage guidance, and runtime permission gating for camera/microphone/media library.
- **Caveats:** Reference docs cover New Architecture-only APIs (`experimental_backgroundImage` CSS gradients), iOS 26+ `expo-glass-effect` availability guards, and pinned `react-native-wgpu`/`three`/`@react-three/fiber` versions for WebGPU. Optional feedback command requires user confirmation.
