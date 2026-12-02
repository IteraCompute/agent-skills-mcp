# Security & Quality Audit — Founder CFO

- **Upstream**: `Jakeschincariol/founder-skill` (`skills/founder-cfo`)
- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`17,896` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `example.json`, `unit_economics.py` (270 lines, 17,896 bytes total).
- **Preflight Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. Full read of `unit_economics.py` confirms it uses Python standard library modules only (`argparse`, `json`, `math`, `sys`) with no network calls, subprocess execution, `eval`/`exec`, or environment variable access. All outputs derive deterministically from the input JSON.
- **Required Permissions / Env Vars**: Local workspace file read/write (`founder/numbers.json`, `founder/cfo.md`, `founder/cfo-sources.md`) and local `python3` execution for `unit_economics.py`. No environment variables or network access required.
- **Caveats**: Optionally reads sibling artifacts (`founder/pricing.md`, `founder/pitch.md`, `founder/panel/results.md`, `founder/board.md`) if present; explicitly notes outputs are not financial, tax, or legal advice.
