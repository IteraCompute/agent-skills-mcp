# Security & Quality Audit — Expo Design System

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-design-system`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`37,171` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate:** `expo-design-system` (`expo/skills`)
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Verdict:** `PASS`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/audit.md`, `references/native-slop.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Permissions & Environment:** No scripts, no secret/env exfiltration, and no external network beacons. Uses read-only local `grep`/`rg`/`ls`/`wc` checks during design-system audits. Includes an optional feedback section referencing `@expo/agent-cli` that explicitly requires user confirmation before sending anything and forbids including secrets or personal data.
- **Caveats:** Documentation and audit-rubric skill only; assumes standard Expo/React Native project conventions or adapts to existing styling libraries (NativeWind, Tamagui, Restyle, Unistyles).
