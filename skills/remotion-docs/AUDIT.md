# Security & Quality Audit — Remotion Docs

- **Upstream**: `remotion-dev/skills` (`skills/remotion-docs`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`3,041` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/remotion-icon.svg`.
- **Preflight Findings**: None reported (`0` critical/high/medium/info); manual review confirmed no prompt injection or unauthorized data exfiltration.
- **Permissions / Env Vars**: Requires outbound HTTPS network access to `plsduol1ca-dsn.algolia.net` and `www.remotion.dev`; no user env vars required.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`). `SKILL.md` includes Remotion's public Algolia documentation search-only API key (`3e42dbd4f895fe93ff5cf40d860c4a85`) for querying the `remotion` docs index.
