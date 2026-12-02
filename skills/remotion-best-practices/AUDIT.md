# Security & Quality Audit — Remotion Best Practices

- **Upstream**: `remotion-dev/skills` (`skills/remotion-best-practices`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `133` (`469,544` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `skills/remotion-best-practices`, `NOASSERTION`, `permissive_for_vendoring: false`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `remotion-create/REFERENCE.md`, `remotion-license/REFERENCE.md`, `remotion-upgrade/REFERENCE.md`, `remotion-maps/techniques/cesium/scripts/prep-cesium-path.mjs`, `remotion-maps/techniques/cesium/assets/CesiumFlythrough.tsx`, `remotion-maps/techniques/maptiler/assets/MapTilerVectorElement.ts`, repo `README.md` & `package.json`, plus regex scan across all 133 files.
- **Preflight Findings Disposition**: 0 findings reported. Helper scripts/components are legitimate Remotion map/Cesium utilities using `YOUR_API_KEY` placeholders for MapTiler/Google 3D Tiles and loading CesiumJS `1.143` from `cesium.com` CDN. No prompt injection, credential exfiltration, or obfuscated execution found.
- **Permissions / Env Vars**: Local Node.js/npm/bun execution for `npx create-video@latest`, `npx remotion studio`, `npx remotion render`, and optional `npx skills update`; MapTiler/Google Maps API keys only if user enables those map templates.
- **Caveats**: Upstream repo has `NOASSERTION` license (`permissive_for_vendoring: false`) and Remotion itself uses a custom commercial/source-available license (`remotion-license/REFERENCE.md`); verify licensing terms before vendoring or commercial redistribution.
