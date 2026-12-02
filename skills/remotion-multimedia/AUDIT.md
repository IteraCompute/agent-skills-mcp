# Security & Quality Audit — Remotion Multimedia

- **Upstream**: `remotion-dev/skills` (`skills/remotion-multimedia`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`7,323` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary — `remotion-multimedia`
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `v4.0.548`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `get-audio-duration.md`, `get-video-dimensions.md`, `get-video-duration.md`, plus repo `README.md` and `package.json`.
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info`. Pure documentation/guidance skill with TypeScript/TSX snippets for the `mediabunny` package; no executable scripts, install hooks, or suspicious directives.
- **Required Permissions / Env Vars**: None required. References standard `mediabunny` APIs (`UrlSource`, `FilePathSource`, `BlobSource`) and `https://mediabunny.dev/llms.txt` as an informational link.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`, no root `LICENSE` file).
