# Security & Quality Audit — CAD-MCP Server

- **Upstream**: `daobataotie/CAD-MCP` (`.`)
- **Pinned Commit**: `daf7502951175e01aba9126a702400186ba2d4f9`
- **License**: `MIT`
- **Category**: `3d-modeling-cad`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `16` (`6,847,391` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

# Security Audit: CAD-MCP Server (`daobataotie/CAD-MCP`)

- **Pinned Commit**: `daf7502951175e01aba9126a702400186ba2d4f9`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `README_en.md`, `pyproject.toml`, `requirements.txt`, `src/__init__.py`, `src/config.py`, `src/server.py`, `src/cad_controller.py`, `src/nlp_processor.py`

## Preflight Findings Disposition
- **Medium (`large-non-text-asset` on `imgs/demo.gif`, 6,645,021 bytes)**: Benign README demonstration GIF. No code execution or credential findings.

## Runtime & Security Notes
- Genuine FastMCP server (`mcp>=1.12,<2`, version `2.0.0`) providing 35 structured tools (plus `drawing://current` resource and `cad-assistant` prompt) to draw, inspect, edit, screenshot, and manage layers/blocks/drawings in AutoCAD, GstarCAD, and ZWCAD.
- Supports both `stdio` and `streamable-http` transports.
- **Required Environment**: Windows OS, Python 3.10+, `pywin32`, and a locally installed AutoCAD/GstarCAD/ZWCAD COM application (`PYTHONIOENCODING=utf-8` recommended on Windows).
- **Caveats**: Windows-only (`pywin32` COM). `send_command` passes raw command strings directly to the CAD command line, and `open_drawing` / `save_drawing` read/write local DWG/DXF paths (marked `destructiveHint=True`).
