# Security & Quality Audit — AnkleBreaker Unity MCP Server

- **Upstream**: `AnkleBreaker-Studio/unity-mcp-server` (`.`)
- **Pinned Commit**: `a669788cd367de7f0b7bfd657a66807a9156628a`
- **License**: `MIT`
- **Category**: `game-engine-3d-dev`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `210` (`15,684,417` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 10`

## AI Security & Quality Review

# Security Audit: `anklebreaker-unity-mcp` (`AnkleBreaker-Studio/unity-mcp-server`)

- **Pinned Commit:** `a669788cd367de7f0b7bfd657a66807a9156628a`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `README.md`, `src/index.js`, `src/config.js`, `src/unity-hub.js`

## Preflight Findings Disposition
- **Medium (`large-non-text-asset` x4):** `icon.png` (5.3 MB) and three showcase GIFs under `docs/` (`unity-mcp-showcase-*.gif`). Benign documentation/extension assets.
- **Medium (`shell-exec-call` x6):** `src/unity-hub.js:2` uses `execFile` (no shell interpolation) with `CONFIG.unityHubPath` and `--headless` argument arrays to invoke Unity Hub CLI. The remaining 5 hits are in `tests/` (`debug-logging.test.mjs`, `live-parrelsync.test.mjs`, `tests/helpers/*`, `tests/unit/http-response-limit.test.mjs`).

## Architecture & Caveats
- Genuine Node.js (`>=18`) stdio MCP server (`anklebreaker-unity-mcp@2.36.0`) exposing 80 core tools plus 260+ on-demand advanced tools for Unity Editor scenes, builds, profiling, multiplayer (MPPM/ParrelSync), and Unity Hub management.
- Communicates locally over loopback (`127.0.0.1:7890-7899`) with the companion `unity-mcp-plugin` installed in Unity Editor projects.
- No undisclosed external endpoints, credential theft, or lifecycle install hooks.
