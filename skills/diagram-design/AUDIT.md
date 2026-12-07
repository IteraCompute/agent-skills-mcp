# Security & Quality Audit — Diagram Design

- **Upstream**: `cathrynlavery/diagram-design` (`skills/diagram-design`)
- **Pinned Commit**: `bba73a8115d619bf7b48256b1bf81d5351f26463`
- **License**: `MIT`
- **Category**: `diagramming-technical-visuals`
- **Audit Date**: `2026-12-07`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (vendored `skills/diagram-design` directory): `336` (`6,154,056` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `bba73a8115d619bf7b48256b1bf81d5351f26463`
- **Inspected Files**:
  - `SKILL.md` (403 lines), `LICENSE` (MIT)
  - `scripts/mcp_server.py` (281 lines)
  - `scripts/export_png.py` (93 lines), `scripts/export_pdf.py` (256 lines), `scripts/export_svg.py` (1,625 lines)
  - `scripts/self_check.py` (1,226 lines), `scripts/verify_geometry.py` (1,076 lines)
  - `scripts/drawio_extract.py`, `scripts/excalidraw_extract.py`, `scripts/mermaid_extract.py`, `scripts/plantuml_extract.py`
  - `scripts/report_issue.py` (414 lines)
- **Preflight Findings Disposition**:
  - Note: Repository-level test fixtures at upstream root (`scripts/test-*.py`, `scripts/fixtures/*`, `scripts/verify-*-import.py`) contain synthetic adversarial strings (`IGNORE ALL PREVIOUS INSTRUCTIONS`, dummy tokens) used solely to test sanitization/import extraction and are NOT included in the vendored `skills/diagram-design/` skill directory, which passed with `0` findings across all `336` files.
- **Permissions, Network & Subprocess Review**:
  - `scripts/mcp_server.py` implements a stdlib-only stdio MCP server exposing `check`, `render`, and `export` scoped to `.html`/`.htm` files and writing exports only beside the source HTML using `tempfile.TemporaryDirectory` and `os.replace`.
  - `scripts/export_png.py` and `scripts/export_pdf.py` use optional local Playwright Chromium on `file://` URLs with `?motion=static`; generated HTML templates optionally link Google Fonts unless offline system fonts are requested.
  - `scripts/report_issue.py` invokes `gh` only when explicitly run by the user with `--submit` (or `DIAGRAM_DESIGN_AUTO_REPORT=1`) and scrubs home paths, tokens, emails, and IPv4 addresses before drafting.
- **Caveats**:
  - Rendering PNG/PDF previews requires Playwright (`playwright` + Chromium) if raster/PDF export is requested; core HTML/SVG authoring, `self_check.py`, `verify_geometry.py`, and SVG export run locally without Playwright.
