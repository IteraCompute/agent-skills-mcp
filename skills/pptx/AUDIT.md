# Security & Quality Audit — PPTX Presentation Builder & Editor

- **Upstream**: `anthropics/skills` (`skills/pptx`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `58` (`1,224,751` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Audit Verdict:** `PASS`  
**Pinned Commit:** `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/pptx`, Apache-2.0)  
**Preflight Disposition:** `0` critical, `0` high, `0` medium, `0` info findings.  

**Inspected Files:** `SKILL.md`, `scripts/apply_theme.js`, `scripts/add_slide.py`, `scripts/clean.py`, `scripts/slide_text.py`, `scripts/thumbnail.py`, `scripts/office/validate.py`, `scripts/office/soffice.py`, and `scripts/office/helpers/__init__.py`.  

**Security & Quality Assessment:**  
- No prompt injection, hidden instructions, or credential/network exfiltration detected.  
- XML parsing uses `defusedxml`; archive extraction in `safe_extract()` enforces symlink rejection and path-traversal checks (`is_relative_to`).  
- `soffice.py` strips external non-`http(s)`/`mailto` relationship targets before rendering.  

**Permissions & Caveats:**  
- Requires local filesystem read/write access and subprocess execution for Node.js (`pptxgenjs`, `jszip`), Python (`python-pptx`, `Pillow`, `defusedxml`, `lxml`), LibreOffice (`soffice`), and Poppler (`pdftoppm`). No API keys or secret environment variables are required.  
- Caveat: On Unix environments where `AF_UNIX` sockets are blocked, `scripts/office/soffice.py` compiles a local C `LD_PRELOAD` shim (`/tmp/lo_socket_shim.so`) using `gcc` solely to let headless LibreOffice exit cleanly.
