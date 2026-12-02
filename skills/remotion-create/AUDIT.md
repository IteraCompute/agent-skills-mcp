# Security & Quality Audit — Remotion Create

- **Upstream**: `remotion-dev/skills` (`skills/remotion-create`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`5,675` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/remotion-icon.svg`, `tailwind.md`, `video-layout.md`.
- **Preflight Findings**: None reported (`0` critical/high/medium/info); manual review confirmed no hidden instructions, credential access, or malicious hooks.
- **Permissions / Env Vars**: Requires Node.js, Git, and filesystem write access to scaffold projects and install npm dependencies; no env vars required.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`). Scaffolding command runs `npx create-video@latest --yes --blank --no-tailwind`, which pulls an unpinned `@latest` package from npm at execution time.
