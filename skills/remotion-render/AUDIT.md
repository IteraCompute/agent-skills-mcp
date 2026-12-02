# Security & Quality Audit — Remotion Render

- **Upstream**: `remotion-dev/skills` (`skills/remotion-render`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`27,163` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary — `remotion-render`
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `v4.0.548`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `opentimeline.md`, `transparent-videos.md`, plus repo `README.md` and `package.json`.
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info`. Pure instructional Markdown covering `npx remotion render`, `npx remotion still`, transparent ProRes/WebM rendering, and OpenTimelineIO (`.otio`) export; no scripts or security red lines present.
- **Required Permissions / Env Vars**: Local filesystem read/write for rendered outputs and localized `.otio` media; optional `--license-key` CLI argument for licensed Remotion rendering (explicitly warns against invalid empty keys).
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`, no root `LICENSE` file). Commercial organizations using Remotion rendering may require a Remotion license key per Remotion licensing terms.
