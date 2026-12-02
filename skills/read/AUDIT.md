# Security & Quality Audit — Read

- **Upstream**: `tw93/Waza` (`plugins/waza/skills/read`)
- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`42,270` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `read` (`tw93/Waza`)

- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `references/read-methods.md`, `scripts/deepseek.py`, `scripts/fetch.sh`, `scripts/fetch_feishu.py`, `scripts/fetch_local.py`, `scripts/fetch_weixin.py` (7 files, 42,270 bytes)
- **Preflight Findings**: `critical: 0, high: 0, medium: 0, info: 0` (clean)
- **Permissions & Environment Variables**:
  - Optional `DEEPSEEK_API_KEY` (only used by `scripts/deepseek.py` for billed `api.deepseek.com/v1/tools/` search/fetch; exits 2 with nothing sent if unset).
  - Optional `FEISHU_APP_ID` and `FEISHU_APP_SECRET` (only used by `scripts/fetch_feishu.py` against `open.feishu.cn/open-apis`).
  - Optional third-party packages (`readability-lxml`, `html2text`, `requests`, `playwright`, `beautifulsoup4`, `lxml`).
- **Assessment & Caveats**: Privacy-first design: `fetch.sh` and `fetch_local.py` perform direct local extraction (explicitly bypassing system proxy env vars via `ProxyHandler({})`) unless `--use-proxy` is explicitly passed to route public URLs through `api.deepseek.com`, `defuddle.md`, or `r.jina.ai`. `SKILL.md` explicitly instructs never to pass authenticated/sensitive URLs to `--use-proxy` and treats fetched content as untrusted data. Note that `read-methods.md` mentions `pip install` / `npm install -g @larksuite/cli` only as optional user setup commands.
