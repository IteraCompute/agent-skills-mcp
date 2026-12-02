# Security & Quality Audit — Amazon Buy Box Monitor API Skill

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-buy-box-monitor-api-skill`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`10,763` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `SKILL.md`, `scripts/amazon_buy_box_monitor_api.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `scripts/amazon_buy_box_monitor_api.py` reads `BROWSERACT_API_KEY` from the environment and transmits only the Bearer header plus `ASIN` and `Marketplace_url` to `https://api.browseract.com/v2/workflow` using template ID `87215742629531801`.
- Properly validates polling completion (`finished` flag with 300s timeout) before retrieving results from `get-task`. No hidden instructions, credential exfiltration, or remote code loading.

### Permissions, Dependencies & Caveats
- **Required Env Vars & Dependencies**: `BROWSERACT_API_KEY`, Python 3, and `requests`.
- **Caveats**: Relies on an external BrowserAct account and hosted workflow template (`87215742629531801`).
