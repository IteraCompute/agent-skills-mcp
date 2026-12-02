# Security & Quality Audit — Amazon Competitor Analyzer

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-competitor-analyzer`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`19,025` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `.env.example`, `SKILL.md`, `amazon_competitor_analyzer.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `.env.example` contains only a placeholder (`YOUR_API_KEY_HERE`). `amazon_competitor_analyzer.py` optionally loads a local `.env` beside the script and sends `BROWSERACT_API_KEY` solely to `https://api.browseract.com/v2/workflow` with template ID `77814333389670716`, then writes CSV/Markdown/JSON reports to the specified output directory.
- No prompt injection, undisclosed exfiltration, or remote code execution.

### Permissions, Dependencies & Caveats
- **Required Env Vars & Dependencies**: `BROWSERACT_API_KEY`, Python 3, `requests` (and optional `python-dotenv`).
- **Caveats**: (1) Prefer `BROWSERACT_API_KEY` env var over `-k/--api-key` CLI flag to avoid exposing secrets in process listings. (2) Line 190/229 expects `results.products` in `get-task` output whereas other skills using template `77814333389670716` read `output.string`, and line 272 applies `:,` formatting to `'N/A'` when `total_count` is missing (caught by `try/except`).
