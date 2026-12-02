# Security & Quality Audit — Secure Development Workflow

- **Upstream**: `trailofbits/skills` (`plugins/building-secure-contracts/skills/secure-workflow-guide`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`21,090` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/trail-of-bits-mark.svg`, `resources/WORKFLOW_STEPS.md` (plus verified manifest for `EXAMPLE_REPORT.md`)
- **Preflight Findings**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (verified clean; 5-step smart contract security workflow guide with no hidden directives or exfiltration).
- **Permissions & Env Vars**: No environment variables or secrets required. Uses local repo read access and optionally invokes local `slither`, `slither-check-upgradeability`, `slither-check-erc`, `slither-prop`, `echidna`, or `manticore` tools.
- **Caveats**: Licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`). Full execution of Steps 1-4 relies on the user having Trail of Bits analysis tools installed locally.
