# Security & Quality Audit — Draw.io Architecture Studio

- **Upstream**: `Agents365-ai/drawio-skill` (`skills/drawio-skill`)
- **Pinned Commit**: `4b05df22fe83e7c709c1b6516747ae07f10a2fcb`
- **License**: `MIT`
- **Category**: `diagramming-technical-visuals`
- **Audit Date**: `2026-12-07`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `198` (`5,231,707` bytes, repo root) / `skills/drawio-skill` (`0` findings)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `4b05df22fe83e7c709c1b6516747ae07f10a2fcb`
- **Inspected Files**:
  - `SKILL.md` (165 lines), `LICENSE` (MIT)
  - `references/security.md` (40 lines)
  - `scripts/diagramctl.py` (638 lines), `scripts/diagramctl_mcp.py` (458 lines), `scripts/diagram_ir.py` (1,480 lines)
  - `scripts/aiicons.py` (219 lines), `scripts/dbxicons.py` (294 lines), `scripts/drawio_cli.py` (67 lines)
  - `scripts/validate.py`, `scripts/prdiff.py`, `scripts/timelapse.py`, `scripts/autolayout.py`
- **Preflight Findings Disposition**:
  - Zero findings (`0` critical, `0` high, `0` medium, `0` info).
- **Permissions, Network & Subprocess Review**:
  - Core Diagram IR, XML generation, validation, query, review, sync, multi-view, and Story HTML workflows run 100% locally with Python 3 stdlib only.
  - Subprocesses (`draw.io`, Graphviz `dot`, `git`) are invoked with explicit argument arrays (`shell=False`) and timeouts.
  - `scripts/aiicons.py` and `scripts/dbxicons.py` enforce strict HTTPS host allowlists (`unpkg.com`, `cdn.simpleicons.org`; `raw.githubusercontent.com`, `api.github.com`, `oieduardorabelo.github.io`) and only fetch remote icon SVGs when `--embed` or `--refresh-manifest` is explicitly passed.
  - `scripts/diagramctl_mcp.py` provides a stdlib-only JSON-RPC 2.0 MCP stdio wrapper over `diagramctl.py` with no network calls.
- **Caveats**:
  - Native PNG/SVG/PDF rendering requires the local `draw.io` desktop CLI (`draw.io.exe` on Windows / `drawio` on macOS/Linux); optional `graphviz` (`dot`) supports automatic layout.
