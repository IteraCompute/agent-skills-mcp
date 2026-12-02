# mcp-brasil Setup

MCP server providing 533 tools across 70 Brazilian public APIs (`mcp-brasil==0.14.0`, MIT code license; see `SOURCES.md` and `ACCEPTABLE_USE.md` for data terms).

## Installation & Launch
Run directly with `uvx`:
```bash
uvx --from mcp-brasil==0.14.0 python -m mcp_brasil.server
```
Or install via `pip install mcp-brasil==0.14.0`.

## Configuration
66 APIs work without keys. Optional environment variables:
- `TRANSPARENCIA_API_KEY`: Portal da Transparência API key.
- `DATAJUD_API_KEY`: DataJud/CNJ API key.
- `META_ACCESS_TOKEN`: Meta Ad Library token for `anuncios_eleitorais`.
- `MCP_BRASIL_TOOL_SEARCH`: `bm25` (default), `code_mode`, or `none`.
- `MCP_BRASIL_DATASETS`: Comma-separated opt-in DuckDB datasets (e.g., `tse_candidatos,tse_bens`).
- `MCP_BRASIL_LGPD_ALLOW_PII`: PII is masked by default; set only with legal basis under LGPD.
