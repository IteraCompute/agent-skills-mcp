# Security & Quality Audit — Code Maturity Assessor

- **Upstream**: `trailofbits/skills` (`plugins/building-secure-contracts/skills/code-maturity-assessor`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`29,681` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/trail-of-bits-mark.svg`, `resources/ASSESSMENT_CRITERIA.md` (and verified manifest for `EXAMPLE_REPORT.md`, `REPORT_FORMAT.md`)
- **Preflight Findings**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (verified clean; pure assessment rubric and reporting templates with no prompt injection or unauthorized network behavior).
- **Permissions & Env Vars**: No environment variables, API keys, or external endpoints required. Needs only local repository read access to inspect contracts, tests, and docs.
- **Caveats**: Licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`), requiring attribution and ShareAlike compliance if redistributed or adapted.
