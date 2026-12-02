# Security & Quality Audit — Remotion License

- **Upstream**: `remotion-dev/skills` (`skills/remotion-license`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`2,127` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/remotion-icon.svg`.
- **Preflight Findings**: None reported (`0` critical/high/medium/info); manual review confirmed no prompt injection, secret access, or unsafe commands.
- **Permissions / Env Vars**: Read-only web fetch to official `remotion.dev/docs/license*` and `terms.md` pages if consulted; no local execution or env vars required.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`). Minimal reference-only skill pointing to official Remotion licensing resources.
