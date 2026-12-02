# Security & Quality Audit — Remotion Markup

- **Upstream**: `remotion-dev/skills` (`skills/remotion-markup`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `59` (`243,811` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary — `remotion-markup`
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `v4.0.548`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `ffmpeg.md`, `remotion-maps/REFERENCE.md`, `remotion-maps/techniques/cesium/assets/flight-path.ts`, `remotion-maps/techniques/cesium/scripts/prep-cesium-path.mjs`, `remotion-maps/techniques/maptiler/assets/MapTilerVectorElement.ts`, plus repo `README.md` and `package.json`.
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info`. No prompt injection, obfuscated loaders, or unauthorized network/secret access found. Embedded map helper script (`prep-cesium-path.mjs`) only processes local GeoJSON geometry.
- **Required Permissions / Env Vars**: None required by default; uses standard Remotion CLI (`npx remotion add`, `npx remotion ffmpeg`, `npx remotion ffprobe`) in a local project workspace. Embedded map sub-references may require provider keys if used.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`, no root `LICENSE` file). Includes nested `remotion-maps/` assets alongside markup best-practice guides.
