# Security & Quality Audit — Auto Ontology MCP

- **Upstream**: `gogoymh/auto-ontology-mcp` (`.`)
- **Pinned Commit**: `f647efa3214a8d6ac930086b0e5d21a01cea21fe`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `142` (`3,885,107` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 2`

## AI Security & Quality Review

- **Pinned Commit**: `f647efa3214a8d6ac930086b0e5d21a01cea21fe`
- **Verdict**: `PASS`
- **Inspected Files**: `pyproject.toml`, `README.md`, `src/auto_ontology_mcp/__init__.py`, `src/auto_ontology_mcp/__main__.py`, `src/auto_ontology_mcp/server.py`, `scripts/check_grading_folder.py`, `tests/test_grading_folder.py`
- **Preflight Findings Disposition**:
  - `large-non-text-asset` (`docs/assets/banner.png`, 1.35 MB): Documentation header image.
  - `bulk-env-access` (`tests/test_grading_folder.py:23`, `env = dict(os.environ)`): Test-only helper copying the process environment to pass `PQ_DOCS` and `PQ_BOTS` overrides to a local pytest fixture script (`scripts/check_grading_folder.py`); no secret serialization or external transmission.
- **Permissions & Env Vars**: Runs locally via Python `>=3.12` and `fastmcp`. Stores local SQLite semantic layers and optional Obsidian vault exports in `~/.auto-ontology-mcp` (configurable via `AUTO_ONTOLOGY_HOME`, `AUTO_ONTOLOGY_SCAN_TABLES`, `AUTO_ONTOLOGY_PII_COLUMNS`, optional `AUTO_ONTOLOGY_MCP_TOKEN` for HTTP mode). No LLM API key required.
