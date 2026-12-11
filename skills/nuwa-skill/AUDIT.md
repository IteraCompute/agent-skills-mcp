# Security & Quality Audit — Nuwa (Cognitive & Mental Model Distillation)

- **Upstream**: `alchaincyf/nuwa-skill` (`.`)
- **Pinned Commit**: `f6bd92f972c79cf40b967551170be16c8b2b0e51`
- **License**: `MIT`
- **Category**: `mental-models-perspectives` (newly added fine-grained domain)
- **Audit Date**: `2026-12-11`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Upstream repo scanned: `205` files (`43,076,833` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 9` (all 9 medium findings are marketing PNG/GIF/PDF/MP4 assets under `promo/`, `assets/`, and root screenshots, which were excluded from the vendored runtime skill directory).

## AI Line-by-Line Inspection

### Inspected Files
- `SKILL.md` (235 lines), `LICENSE` (MIT), `package.json`
- `references/diagnose-playbook.md`, `references/research-playbook.md`, `references/extraction-framework.md`, `references/skill-template.md`, `references/validation-playbook.md`, `references/fidelity-scorecard.md`, `references/special-cases.md`, `references/about-author.md`
- `scripts/download_subtitles.sh` (64 lines), `scripts/merge_research.py` (208 lines), `scripts/quality_check.py` (415 lines), `scripts/srt_to_transcript.py` (115 lines)

### Findings & Notes
- **Python Helpers (`merge_research.py`, `quality_check.py`, `srt_to_transcript.py`)**: Pure standard-library Python (`re`, `sys`, `pathlib`) performing local Markdown/SRT/VTT parsing and structural validation. Zero network calls, zero `subprocess`/`eval`/`exec`, zero credential access.
- **Shell Script (`scripts/download_subtitles.sh`)**: Uses `mktemp -d` with `EXIT` cleanup trap and double-quoted `"$URL"` passed to `yt-dlp --skip-download` solely when the user explicitly requests YouTube subtitle extraction; no `curl | sh` or unpinned remote script execution.
- **Prompt Hygiene (`SKILL.md`)**: Enforces strict evidence sourcing, non-fabrication rules, holdout verification, and user consent reminders when working with non-public individuals. Note: `SKILL.md:224-235` includes an optional read-only `git ls-remote --tags` version check (only when inside a git clone and respects `.last-update-check` set to `off`); it never auto-downloads or auto-updates files.
- **Vendoring Scope**: Only core runtime skill files (`SKILL.md`, `LICENSE`, `references/*`, `scripts/*`) are vendored; large upstream marketing assets (`promo/`, `assets/*.gif`, root `.png`/`.jpg`) and `examples/` are omitted to keep the catalog lightweight.
