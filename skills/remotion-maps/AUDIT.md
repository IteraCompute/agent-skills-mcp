# Security & Quality Audit — Remotion Maps

- **Upstream**: `remotion-dev/skills` (`skills/remotion-maps`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `23` (`109,533` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary — `remotion-maps`
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `v4.0.548`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `techniques/static-map/TECHNIQUE.md`, `techniques/mapbox/TECHNIQUE.md`, `techniques/maplibre/TECHNIQUE.md`, `techniques/maptiler/TECHNIQUE.md`, `techniques/cesium/TECHNIQUE.md`, `techniques/cesium/assets/CesiumFlythrough.tsx`, `techniques/cesium/assets/flight-path.ts`, `techniques/cesium/scripts/prep-cesium-path.mjs`, `techniques/cesium/references/3d-data-sources.md`, `techniques/maptiler/assets/MapTilerVectorElement.ts`, plus repo `README.md` and `package.json`.
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info`. No prompt injection, hidden instructions, credential harvesting, or unpinned remote shell execution detected. `prep-cesium-path.mjs` performs local GeoJSON path smoothing only.
- **Required Permissions / Env Vars**: Local file read/write for GeoJSON path preparation. Runtime map rendering requires user-supplied API keys (replacing `YOUR_API_KEY` / `YOUR_MAPBOX_ACCESS_TOKEN` or setting `REMOTION_*` env vars) when using Mapbox, MapTiler, or Google Map Tiles API; MapLibre works without an API key.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`, no root `LICENSE` file). `CesiumFlythrough.tsx` loads CesiumJS pinned to `1.143` from `cesium.com`, and `maps-maplibre` loads a worker script from `unpkg.com` matching `maplibregl.getVersion()`.
