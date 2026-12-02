# Security & Quality Audit — Founder Pricing

- **Upstream**: `Jakeschincariol/founder-skill` (`skills/founder-pricing`)
- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **License**: `MIT`
- **Category**: `business-strategy-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`10,737` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `founder-pricing`

- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md` (85 lines), `van_westendorp.py` (172 lines)
- **Preflight Findings**: None (`0 critical, 0 high, 0 medium, 0 info`).
- **Security Review**: `van_westendorp.py` uses Python standard library modules only (`argparse`, `csv`, `glob`, `json`, `os`, `sys`) to compute Van Westendorp price sensitivity points (`PMC`, `PME`, `OPP`, `IPP`) from JSON answer folders or CSV survey files. Contains no network calls, no subprocess execution, no obfuscation, and no secret/credential access. `SKILL.md` prohibits fake anchor prices and explicitly notes simulated buyer answers are only for choosing real-world price tests.
- **Required Permissions & Env Vars**: No environment variables or API keys required. Requires Python 3 and read/write access to `founder/` artifacts (`founder/panel/answers`, `founder/competitors.md`, `founder/numbers.json`, `founder/pricing-curve.md`, `founder/pricing.md`), plus optional public competitor pricing lookup.
- **Caveats**: `van_westendorp.py` operates standalone on survey CSVs or JSON folders (requiring at least 5 complete ordered responses). Step 3 of `SKILL.md` optionally references `../founder-cfo/unit_economics.py` for margin checks if the sibling `founder-cfo` skill is installed.
