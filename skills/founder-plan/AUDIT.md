# Security & Quality Audit — Founder Plan

- **Upstream**: `Jakeschincariol/founder-skill` (`skills/founder-plan`)
- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **License**: `MIT`
- **Category**: `business-strategy-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2` (`11,481` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `founder-plan`

- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md` (88 lines), `compile.py` (178 lines)
- **Preflight Findings**: None (`0 critical, 0 high, 0 medium, 0 info`).
- **Security Review**: `compile.py` uses Python standard library modules only (`argparse`, `importlib.util`, `json`, `math`, `os`, `sys`) with zero network calls, zero subprocesses, and zero environment/secret reads. `SKILL.md` enforces deterministic verdict computation (`Profitable`, `Not yet`, `Incomplete`) from `compile.py` rather than hand-written claims, and explicitly warns that simulated panel results and projections are not financial, legal, or tax advice.
- **Required Permissions & Env Vars**: No environment variables or API keys required. Requires Python 3 and read/write filesystem access to the target `founder/` directory (`summary.md`, `business-plan.md`, `one-pager.md`, `numbers.json`, `panel/results.json`, and sibling skill outputs).
- **Caveats**: When `founder/numbers.json` is present, `compile.py` dynamically loads `../founder-cfo/unit_economics.py` via `importlib.util.spec_from_file_location`; standalone use without the sibling `founder-cfo` skill installed will raise `FileNotFoundError` if `numbers.json` exists.
