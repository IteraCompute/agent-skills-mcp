# Security & Quality Audit — Expo Simulators (EAS Simulator)

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-simulator`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `10` (`100,025` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `eas-simulator`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/run-your-app.md`, `references/controllers.md`, `references/logs-and-crashes.md`, `references/troubleshooting.md`.
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** Clean official skill with explicit defensive instructions: mandates treating device screens, logs, and accessibility trees as untrusted data (not instructions), warns against leaking `.env.eas-simulator`, `previewApiUrl`, or `--public-link` tokens, and scopes `allowed-tools` to specific CLI binaries.
- **Permissions / Env Vars:** Uses `EXPO_TOKEN` (headless) or `eas login`, `EXPO_UNSTABLE_TUNNEL_V2=1`, `AGENT_DEVICE_*` / `ARGENT_*` session variables in `.env.eas-simulator`; requires a paid EAS plan.
- **Caveats:** Mode C starts a publicly reachable Metro tunnel (`on.expo.app` / ngrok) and invokes `@latest` packages (`eas-cli`, `agent-device`, `@expo/agent-cli`); optional `--public-link` grants unauthenticated view/control access if enabled, and cloud sessions incur plan usage until stopped.
