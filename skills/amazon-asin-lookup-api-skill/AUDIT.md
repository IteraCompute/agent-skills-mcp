# Security & Quality Audit — Amazon ASIN Lookup API Skill

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-asin-lookup-api-skill`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`10,356` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `SKILL.md`, `scripts/amazon_asin_lookup_api.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `scripts/amazon_asin_lookup_api.py` reads `BROWSERACT_API_KEY` from the environment and sends it solely as a Bearer token to the documented `https://api.browseract.com/v2/workflow` endpoints (`run-task-by-template`, `get-task-status`, `get-task`) with template ID `77814333389670716` and the user-supplied `ASIN`.
- Polling properly tracks completion (`finished` flag with 300s timeout) and retrieves `output.string` or JSON fallback. No prompt injection, undisclosed exfiltration, or unpinned remote execution.

### Permissions, Dependencies & Caveats
- **Required Env Vars & Dependencies**: `BROWSERACT_API_KEY` (third-party BrowserAct account/API key), Python 3, and `requests`.
- **Caveats**: Relies on an external hosted BrowserAct workflow template (`77814333389670716`).
