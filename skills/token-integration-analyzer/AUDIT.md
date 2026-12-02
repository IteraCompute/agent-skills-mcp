# Security & Quality Audit — Token Integration Analyzer

- **Upstream**: `trailofbits/skills` (`plugins/building-secure-contracts/skills/token-integration-analyzer`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`33,411` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **Inspected Files**: `SKILL.md` (362 lines), `agents/openai.yaml`, `assets/trail-of-bits-mark.svg`, `resources/ASSESSMENT_CATEGORIES.md` (571 lines), and `resources/REPORT_TEMPLATES.md` (141 lines).
- **Preflight Findings**: `0` findings (`critical: 0, high: 0, medium: 0, info: 0`). Manual review confirmed no prompt injection, secret exfiltration, or remote code loaders.
- **Permissions & Env Vars**: No hardcoded secrets or required env vars; optionally uses local `slither` CLI tools or a user-supplied `RPC_URL` if on-chain contract querying is requested.
- **Caveats**: Repository is licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`), carrying share-alike obligations for vendored redistribution.
