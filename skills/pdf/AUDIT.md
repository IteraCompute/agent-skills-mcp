# Security & Quality Audit — PDF Processing & Forms

- **Upstream**: `anthropics/skills` (`skills/pdf`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `12` (`70,612` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/pdf`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `FORMS.md`, `REFERENCE.md`, `scripts/check_bounding_boxes.py`, `scripts/check_fillable_fields.py`, `scripts/convert_pdf_to_images.py`, `scripts/create_validation_image.py`, `scripts/extract_form_field_info.py`, `scripts/extract_form_structure.py`, `scripts/fill_fillable_fields.py`, `scripts/fill_pdf_form_with_annotations.py` (12 files total; Apache-2.0).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: Local file read/write only; relies on Python packages (`pypdf`, `pdfplumber`, `pdf2image`, `Pillow`) and optional CLI tools (`poppler-utils`/`pdftoppm`, `qpdf`, `pdftk`, `pytesseract`, ImageMagick). No network requests or secret access.
- **Caveats**: `fill_fillable_fields.py` includes a local runtime patch on `pypdf.generic.DictionaryObject.get_inherited` for choice field `/Opt` pairs; strictly scoped to local PDF form filling.
