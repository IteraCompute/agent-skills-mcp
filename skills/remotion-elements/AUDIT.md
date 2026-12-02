# Security & Quality Audit — Remotion Elements

- **Upstream**: `remotion-dev/skills` (`skills/remotion-elements`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`7,141` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/remotion-icon.svg`.
- **Preflight Findings**: None reported (`0` critical/high/medium/info); manual review confirmed no prompt injection or covert exfiltration.
- **Permissions / Env Vars**: Requires Node.js CLI execution (`npx remotion elements add-library` / `use`), network access to Element library URLs, and project write access; no env vars required.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`). Installing an Element copies external `.element.tsx` source code and npm packages into the project; the skill explicitly instructs installing only from user-provided or trusted Element libraries and using `--dry-run` first.
