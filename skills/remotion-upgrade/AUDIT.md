# Security & Quality Audit — Remotion Upgrade

- **Upstream**: `remotion-dev/skills` (`skills/remotion-upgrade`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`3,592` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `remotion-upgrade`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml` (3 files total including `assets/remotion-icon.svg`).
- **Preflight Findings Disposition:** `0` critical, `0` high, `0` medium, `0` info.
- **Security Review:** No prompt injection, credential harvesting, or obfuscated payloads found. Instructions guide the agent to upgrade `remotion`, `@remotion/*`, and aligned auxiliary packages (`zod`, `mediabunny`, `@huggingface/transformers`) using standard npm/package-manager commands and `npx remotion upgrade`.
- **Permissions / Env Vars:** Requires local filesystem access to `package.json`/lockfiles and npm registry access via package manager / `npx`.
- **Caveats:** Upstream repository (`remotion-dev/skills`) reports `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`), and fallback step 4 invokes `npx skills update ... --yes` without a pinned CLI version.
