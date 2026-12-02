# Security & Quality Audit — DOCX Document Toolkit

- **Upstream**: `anthropics/skills` (`skills/docx`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `61` (`1,190,576` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/docx`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `scripts/accept_changes.py`, `scripts/comment.py`, `scripts/merge_runs.py`, `scripts/office/soffice.py`, `scripts/office/validate.py`, `scripts/office/helpers/__init__.py`, `scripts/office/helpers/pptx_*.py`, `scripts/office/validators/{base,docx,pptx,redlining}.py` (61 files total including OOXML XSD schemas and XML templates).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: Local filesystem read/write; optional external tools (`docx` npm package, `pandoc`, LibreOffice `soffice`, `pdftoppm`, `gcc`). No API keys or outbound network requests.
- **Caveats**: Uses `defusedxml`, symlink/path-traversal checks (`safe_extract`), and external `.rels` link stripping during LibreOffice rendering. `soffice.py` compiles a local C `LD_PRELOAD` shim (`/tmp/lo_socket_shim.so`) via `gcc` only if `AF_UNIX` sockets are blocked in a sandbox, and `accept_changes.py` writes a StarBasic macro under `/tmp/libreoffice_docx_profile` (POSIX-style temp path).
