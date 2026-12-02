# Security & Quality Audit — Amazon Best Selling Products Finder API Skill

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-best-selling-products-finder-api-skill`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2` (`10,509` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `SKILL.md`, `scripts/amazon_best_selling_products_finder_api.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `scripts/amazon_best_selling_products_finder_api.py` sends `BROWSERACT_API_KEY` solely as a Bearer token to `https://api.browseract.com/v2/workflow` with template ID `85569073892601737` and user-provided `KeyWords`, `Date_limit`, and `Marketplace_url`. No exfiltration, hidden instructions, or malicious code.
- **Functional Bug Found**: On lines 54–66 of `scripts/amazon_best_selling_products_finder_api.py`, `if status == "finished": break` exits the polling loop directly into `print("Error: Task polling timed out...")` and `return None` (missing a `finished` flag check), rendering lines 69–83 (result retrieval) unreachable without patching the script.

### Permissions, Dependencies & Caveats
- **Required Env Vars & Dependencies**: `BROWSERACT_API_KEY`, Python 3, and `requests`.
- **Caveats**: The bundled script requires fixing lines 54–66 before it can return API results.
