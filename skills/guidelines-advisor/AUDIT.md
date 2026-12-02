# Security & Quality Audit — Smart Contract Guidelines Advisor

- **Upstream**: `trailofbits/skills` (`plugins/building-secure-contracts/skills/guidelines-advisor`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`31,866` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/trail-of-bits-mark.svg`, `resources/ASSESSMENT_AREAS.md` (plus verified manifest for `DELIVERABLES.md`, `EXAMPLE_REPORT.md`)
- **Preflight Findings**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (verified clean; advisory prompt/checklist covering 11 smart contract engineering and security areas with no unsafe instructions).
- **Permissions & Env Vars**: No environment variables or credentials required. Requires local read access to smart contract source/tests/docs; optionally uses local `slither` printers if available.
- **Caveats**: Licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`), requiring attribution and ShareAlike terms if vendored or redistributed.
