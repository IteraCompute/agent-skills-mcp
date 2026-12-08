# Security & Quality Audit — Translate Book

- **Upstream**: `deusyu/translate-book` (`.`)
- **Pinned Commit**: `ca755c9beb1ff14c3de8ca99ac92d6d647009819`
- **License**: `MIT`
- **Category**: `book-document-translation`
- **Audit Date**: `2026-12-08`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (vendored `skills/translate-book` runtime subset): `19`
- Upstream full-repo scan: `62` files (`critical: 0`, `high: 0`, `medium: 12` confined to `tests/process_guard*.py`, `tests/test_process_guard.py`, and `tests/baselines/standard-alice/standard-alice.epub`). Repo-root `tests/`, `assets/poster/`, `.github/`, and `.claude/` were excluded during vendoring.

## AI Security & Quality Review

- **Inspected Files**:
  - `SKILL.md` (784 lines), `LICENSE` (MIT)
  - `scripts/convert.py`, `scripts/calibre_runner.py`, `scripts/calibre_html_publish.py`, `scripts/bilingual.py`, `scripts/chunk_context.py`, `scripts/figure_text.py`, `scripts/glossary.py`, `scripts/manifest.py`, `scripts/merge_meta.py`, `scripts/meta.py`, `scripts/merge_and_build.py`, `scripts/run_state.py`
- **Security & Robustness Review**:
  - `SKILL.md` explicitly mandates passing file paths and book text via JSON/text files rather than shell interpolation ("External Text and the Shell"), preventing command injection from untrusted book titles or passages.
  - Scripts operate purely locally via `subprocess.Popen`/`subprocess.run` with explicit argv lists (`ebook-convert`, `pandoc`, optional `mineru-kit`/`marker_single`/`docling`), atomic temp-file writes, path-containment checks (`OwnDir`), and strict JSON schema validation (`meta.py`, `glossary.py`).
  - Zero network calls, zero telemetry, and zero credential access.
- **Caveats**:
  - Requires a POSIX environment (macOS, Linux, or Windows WSL; scripts exit early on native Windows `os.name == "nt"`).
  - Requires `python3`, `pandoc`, and Calibre (`ebook-convert`) locally; layout-aware PDF parsers (`mineru`, `marker`, `docling`) are optional and user-consented.
