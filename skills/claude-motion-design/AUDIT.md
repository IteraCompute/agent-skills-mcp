# Security & Quality Audit — Claude Motion Design

- **Upstream**: `howseen-ai/claude-motion-design` (`skill/motion-design`)
- **Pinned Commit**: `3d90d349ef3fdde9b7e89de4df4a2159c9e8697f`
- **License**: `MIT`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-09`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (`skill/motion-design`): `15` upstream files (`74,698` bytes) + repo `LICENSE`
- Findings (`skill/motion-design`): `critical: 0`, `high: 0`, `medium: 0`, `info: 0`
- Full repo scan: `24` files (`critical: 0`, `high: 0`, `medium: 1` for `examples/howseen-launch/preview.gif`, not vendored)

## AI Security & Quality Review

- **Inspected Files (100% of vendored files)**:
  - `SKILL.md` (175 lines), `LICENSE` (MIT)
  - `scripts/render_template.py` (150 lines), `scripts/audio_template.py` (45 lines), `scripts/analyze_song.py` (19 lines)
  - `scripts/mcp21_client.py` (41 lines), `scripts/mixkit_sfx_search.py` (13 lines), `scripts/svgl_logos.py` (18 lines)
  - `scripts/remake/BRIEF_TEMPLATE.md`, `core.js`, `index.html`, `remake_analyze.py`, `remake_qa.py`, `remake_render.py`, `remake_stub.py`, `remake_sync.py`
- **Network & Subprocess Review**:
  - `render_template.py`, `audio_template.py`, `analyze_song.py`, and `scripts/remake/*.py` operate locally over `http://localhost:876x` using Playwright Chromium, `imageio_ffmpeg`, `numpy`, and `PIL` with argument lists (`subprocess.run([...])`, no `shell=True`) and zero remote uploads.
  - `mixkit_sfx_search.py` fetches public sound-effect listings from `https://mixkit.co/free-sound-effects/<tag>/` via `urllib.request`.
  - `svgl_logos.py` fetches public SVG brand icons via `https://api.svgl.app` into `./assets/svg/`.
  - `mcp21_client.py` is an optional CLI helper that reads `API_KEY_21ST` (or `~/.config/21st.key`) and sends JSON-RPC requests only to `https://21st.dev/api/mcp` when explicitly invoked by the user.
- **Caveats**:
  - `SKILL.md` and `scripts/remake/core.js` retain some author studio defaults (Howseen workdir/palette references) and macOS font path `/System/Library/Fonts/Helvetica.ttc` in `remake_sync.py`/`remake_render.py` (`remake_render.py` falls back to `ImageFont.load_default()`; adjust the font path for Linux/Windows if using `remake_sync.py split`).
  - Rendering requires local Python packages (`playwright`, `imageio-ffmpeg`, `numpy`, `pillow`) and Chromium installed via Playwright.
