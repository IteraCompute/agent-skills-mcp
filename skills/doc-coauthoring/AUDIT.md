# Security & Quality Audit — Doc Co-Authoring Workflow

- **Upstream**: `anthropics/skills` (`skills/doc-coauthoring`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `NOASSERTION`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`16,190` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/doc-coauthoring`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md` (1 file, 16,190 bytes; no scripts or executables).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: None required by the skill itself; optionally uses user-configured workspace connectors (e.g., Slack, Google Drive, SharePoint) only when confirmed by the user.
- **Caveats**: Clean instructional workflow with no prompt injection, secret exfiltration, or remote code execution. Marked `PASS_WITH_NOTES` because `license_spdx` is `NOASSERTION` and `permissive_for_vendoring` is `false` due to the absence of a `LICENSE.txt` inside this skill subdirectory.
