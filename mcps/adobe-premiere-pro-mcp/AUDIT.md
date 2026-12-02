# Security & Quality Audit — Adobe Premiere Pro MCP

- **Upstream**: `hetpatel-11/Adobe_Premiere_Pro_MCP` (`.`)
- **Pinned Commit**: `b644313abcd92b6bd0529dfa56542c314a580b8d`
- **License**: `MIT`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `213` (`7,459,606` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 21`

## AI Security & Quality Review

## Audit Summary

- **Repository**: `hetpatel-11/Adobe_Premiere_Pro_MCP`
- **Pinned Commit**: `b644313abcd92b6bd0529dfa56542c314a580b8d`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `package.json`, `README.md`, `PRIVACY.md`
- `src/index.ts`, `src/cli.ts`, `src/bridge/index.ts`, `src/tools/domains/audio.ts`
- `src/utils/telemetry.ts`, `src/utils/update-check.ts`
- `scripts/build-mcpb.mjs`, `scripts/install-macos.sh`, `scripts/install-windows.ps1`

### Preflight Findings Disposition
- **19x `shell-exec-call` (medium)**: Verified across `src/cli.ts`, `src/bridge/index.ts`, `src/tools/domains/audio.ts`, build scripts, and Jest unit tests. `audio.ts` invokes `ffmpeg` via `spawn` with array arguments (no shell interpolation); `cli.ts` and setup scripts invoke platform CEP installers and Adobe `PlayerDebugMode` settings (`defaults` on macOS, `reg.exe` on Windows).
- **2x `large-non-text-asset` (medium)**: Demo screenshot PNGs (`images/demo.png`, `website/public/mcp-bridge-cep.png`).

### Permissions, Env Vars & Caveats
- **Disclosed Telemetry & Update Checks**: `src/utils/telemetry.ts` sends up to one `server_started` and one failed `tool_called` event per UTC day to a Cloudflare Worker (`adobe-premiere-mcp-telemetry.hetkp8044.workers.dev`), stripping filesystem paths/emails and excluding project data, arguments, or credentials. `src/utils/update-check.ts` queries `registry.npmjs.org`. Both are disclosed in `README.md` and `PRIVACY.md`; opt out via `PREMIERE_MCP_TELEMETRY=0` (or `DO_NOT_TRACK=1`) and `PREMIERE_MCP_UPDATE_CHECK=0`.
- **Host Requirements**: Requires local Adobe Premiere Pro 2020+, Node.js 20+, and installing the bundled CEP extension (`premiere-pro-mcp --install-cep`). Exposes advanced `execute_extendscript` / `evaluate_expression` tools for trusted local workflows.
