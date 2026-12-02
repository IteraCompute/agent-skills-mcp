# Security & Quality Audit — Amazon Listing Competitor Analysis Skill

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-listing-competitor-analysis-skill`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`18,183` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files:** `SKILL.md`, `scripts/amazon_listing_competitor_analysis.py`
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** `scripts/amazon_listing_competitor_analysis.py` makes standard HTTPS requests via `requests` exclusively to `https://api.browseract.com/v2/workflow` (`run-task-by-template`, `get-task-status`, `get-task`) using `BROWSERACT_API_KEY` as a Bearer token. No shell execution, dynamic `eval`, obfuscation, or hidden exfiltration paths were found. `SKILL.md` provides a clear two-phase competitive intelligence framework grounded in extracted data.
- **Required Permissions / Env Vars:** `python`, network access to `api.browseract.com`, and `BROWSERACT_API_KEY`.
- **Caveats:** Depends on a third-party BrowserAct account/subscription and sends target ASIN and marketplace URL inputs to `api.browseract.com`; polling timeout is up to 900 seconds.
