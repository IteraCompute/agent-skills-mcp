# Security & Quality Audit — XLSX Spreadsheet Creation & Editing

- **Upstream**: `anthropics/skills` (`skills/xlsx`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `53` (`1,189,125` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/xlsx`, `Apache-2.0`, `permissive_for_vendoring: true`)
- **Inspected Files**: `SKILL.md`, `LICENSE.txt`, `scripts/recalc.py`, `scripts/office/soffice.py`, `scripts/office/validate.py`, `scripts/office/helpers/__init__.py`, `scripts/office/helpers/pptx_*.py`, `scripts/office/validators/{__init__,base,docx,pptx,redlining}.py`.
- **Preflight Disposition**: 0 findings (`critical: 0, high: 0, medium: 0, info: 0`).
- **Security Review**: No prompt injection, no credential/secret access, no external network beacons. `recalc.py` runs local LibreOffice (`soffice --headless`) on a temporary copy and safely parses XML via `defusedxml`/`expat`. `soffice.py` strips external non-web/mailto `.rels` links during conversion and compiles a local C `LD_PRELOAD` `AF_UNIX` fallback shim in `/tmp` via `gcc` only when sandboxed sockets fail.
- **Required Permissions / Env**: Local filesystem read/write; Python packages (`openpyxl`, `pandas`, `markitdown`, `defusedxml`, `lxml`), LibreOffice (`soffice`), and optional `gcc` in restricted Linux sandboxes. No secrets or env vars required.
