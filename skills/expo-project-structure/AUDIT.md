# Security & Quality Audit — Expo Project Structure

- **Upstream**: `expo/skills` (`plugins/expo/skills/expo-project-structure`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`7,382` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `expo-project-structure`

- **Verdict**: `PASS`
- **Upstream / Commit**: `expo/skills` (`plugins/expo/skills/expo-project-structure`) @ `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Behavior & Permissions**: Pure markdown/YAML guidance defining recommended directory layout (`src/app/`, `components/`, `screens/`, `server/`, platform extensions, colocated tests/styles) strictly for new Expo Router projects. Contains no executable scripts, no network operations, and no env var requirements.
- **Caveats**: Explicitly warns never to restructure existing apps; includes an optional user-consented feedback instruction via `@expo/agent-cli`.
