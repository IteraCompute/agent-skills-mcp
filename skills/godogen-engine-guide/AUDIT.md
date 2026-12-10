# Security & Quality Audit — Godogen Engine Guide

- **Upstream**: `htdt/godogen` (`skills/engine-guide`)
- **Pinned Commit**: `07eaa1d11e82dc15bfdee1fcda994ec09cb6d965`
- **License**: `MIT`
- **Category**: `game-development`
- **Audit Date**: `2026-12-10`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Full repository scan (`htdt/godogen`): `25` files (`135,985` bytes), `LICENSE` (`MIT`)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Inspected Files (100% of vendored files)**:
  - `SKILL.md` (36 lines), `LICENSE` (MIT)
  - `setup.md` (28 lines), `godot.md` (65 lines), `godot-gdscript.md` (73 lines)
  - `bevy.md` (49 lines), `babylon.md` (35 lines), `threejs.md` (33 lines), `html.md` (25 lines)
- **Content & Safety Findings**:
  - Pure Markdown technical engineering guides covering engine selection, project structure, build-time scene packing, silent-failure checks, and deterministic frame/video capture (`godot --write-movie`, Bevy offscreen `RenderTarget::Image`, headless Chrome + `ffmpeg`).
  - Zero bundled executable scripts, zero hidden prompt-override directives, zero credential/environment variable harvesting, and zero unpinned `curl | sh` pipes (`setup.md:13` only queries `api.github.com/repos/godotengine/godot/releases/latest` for version discovery).
  - Browser engine dev-server examples in `babylon.md`, `threejs.md`, and `html.md` bind Vite to `0.0.0.0:5173` for LAN/tunnel previews; users on untrusted networks should restrict `host` to `127.0.0.1` when remote preview is unnecessary.
