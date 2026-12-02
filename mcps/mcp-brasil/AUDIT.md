# Security & Quality Audit — mcp-brasil

- **Upstream**: `Mcp-Brasil/mcp-brasil` (`.`)
- **Pinned Commit**: `2efb258370b125bbf190884283ae10f209b9d335`
- **License**: `MIT`
- **Category**: `government-public-data`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `898` (`5,075,332` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `2efb258370b125bbf190884283ae10f209b9d335`  
**License:** `MIT` (code; individual data sources and compliance rules governed by `SOURCES.md` and `ACCEPTABLE_USE.md`)  

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `.env.example`, `README.md`, `ACCEPTABLE_USE.md`
- `src/mcp_brasil/__init__.py`, `src/mcp_brasil/server.py`, `src/mcp_brasil/settings.py`

### Preflight Disposition
- Preflight reported `0` critical/high/medium/info findings.

### Security & Quality Notes
- Genuine Python `fastmcp` server (`mcp-brasil==0.14.0`) exposing 533 tools across 70 Brazilian public-data integrations (IBGE, BCB, Câmara, Senado, Portal da Transparência, DataJud, TSE, INPE, ANVISA, etc.) with BM25 tool search discovery and optional opt-in DuckDB local datasets (`MCP_BRASIL_DATASETS`).
- Good security hygiene: `settings.py` avoids walking parent directories on `load_dotenv()`, `server.py` passes `show_banner=False` to avoid startup PyPI network checks, and PII columns in local datasets are masked by default unless `MCP_BRASIL_LGPD_ALLOW_PII` is explicitly set.
- **Optional environment variables:** 66 APIs need no key; `TRANSPARENCIA_API_KEY`, `DATAJUD_API_KEY`, `META_ACCESS_TOKEN`, `DADOS_GOV_BR_API_KEY`, `BRAPI_TOKEN`, and `ANTHROPIC_API_KEY` (only for LLM recommendation/planning tools) are optional. Operators must comply with `ACCEPTABLE_USE.md` and LGPD rules.
