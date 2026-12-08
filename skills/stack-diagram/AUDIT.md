# Security & Quality Audit — Stack Diagram

- **Upstream**: `caru-ini/stack-diagram` (`skills/stack-diagram`)
- **Pinned Commit**: `1b375941783ff0b1503b91afa079cdf59a966523`
- **License**: `MIT` (bundled Geist & JetBrainsMono fonts are `SIL OFL 1.1`)
- **Category**: `diagramming-technical-visuals`
- **Audit Date**: `2026-12-08`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (vendored `skills/stack-diagram` directory): `19` (`349,984` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Inspected Files**:
  - `SKILL.md` (151 lines), `LICENSE` (MIT + SIL OFL 1.1 notice)
  - `references/geometry.md` (67 lines), `references/tsx.md` (41 lines)
  - `scripts/build.py` (51 lines), `scripts/fetch_icons.py` (589 lines), `scripts/render_png.py` (98 lines), `scripts/share.py` (220 lines)
- **Network & Subprocess Review**:
  - `scripts/fetch_icons.py` uses Python stdlib `urllib.request` over HTTPS to fetch unmodified brand logos from `api.svgl.app`, `raw.githubusercontent.com` (`devicons`, `kubernetes/community`, `cncf/artwork`, pinned `databricks-architecture-icons` commit), `cdn.jsdelivr.net` (`gilbarbara/logos`, `lucide-static`), and official AWS/GCP/Azure icon zip packages.
  - `scripts/build.py` performs pure local file reading and base64 data-URI substitution with no network or subprocess calls.
  - `scripts/render_png.py` invokes local Playwright Chromium on `file://` URLs (`--no-sandbox` flag used for containerized environments); no remote uploads.
  - `scripts/share.py` uploads PNGs to `https://stacks.caru.moe` (overridable via `STACK_DIAGRAM_GALLERY`) ONLY when explicitly invoked by the user after two explicit confirmation steps (`SKILL.md` Step 7) and stores delete keys locally in `~/.config/stack-diagram/gallery.json`.
- **Caveats**:
  - Network access is needed when `fetch_icons.py` fetches external brand SVGs/icon packs; PNG rendering requires `playwright` and Chromium installed locally.
