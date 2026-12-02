# Security & Quality Audit — EAS Workflows

- **Upstream**: `expo/skills` (`plugins/expo/skills/eas-workflows`)
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `4` (`8,667` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`eas-workflows`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `a857fb5364531d58c6e702b3398acfbf40bbaf4b` (`expo/skills`, MIT)
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `scripts/fetch.js`, `scripts/package.json`
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info). `scripts/package.json` has no dependencies or install hooks. `scripts/fetch.js` is a clean Node ESM HTTP client using `fetch()` and ETag/Cache-Control caching under `scripts/.cache/`.
- **Permissions & Environment**: `allowed-tools` grants `Read`, `Write`, `Bash(node:*)`, `Bash(npx *eas-cli@*)`, and `Bash(npx --yes @expo/agent-cli@latest *)`. Validation via `eas-cli workflow:validate` requires an authenticated EAS session and linked Expo project.
- **Caveats**: Uses unpinned `@latest` tags via `npx --yes`; `scripts/fetch.js` accepts an arbitrary URL argument when invoked by the agent (documented for `api.expo.dev` and `raw.githubusercontent.com/expo/expo`); EAS workflow runs consume paid build/compute minutes.
