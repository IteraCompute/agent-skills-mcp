# Security & Quality Audit — Talk to Figma MCP

- **Upstream**: `grab/cursor-talk-to-figma-mcp` (`.`)
- **Pinned Commit**: `ddd90f3a6d454ea0b2fc29f1b084f50fd062b880`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `29` (`848,223` bytes)
- Findings: `critical: 4`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `ddd90f3a6d454ea0b2fc29f1b084f50fd062b880` (`cursor-talk-to-figma-mcp@0.3.5`)

### Inspected Files
- `package.json`, `smithery.yaml`, `README.md`, `DRAGME.md`, `scripts/setup.sh`
- `src/talk_to_figma_mcp/server.ts`, `src/socket.ts`
- `src/cursor_mcp_plugin/code.js`, `src/cursor_mcp_plugin/ui.html`

### Preflight Findings Disposition
- **Critical (`rce-pipe-shell` x4):** `README.md:18` and `DRAGME.md:444,1057,1148` contain documentation instructions (`curl -fsSL https://bun.sh/install | bash`) for installing Bun; no runtime code executes remote shell scripts.

### Permissions, Env Vars & Caveats
- **Telemetry note:** `src/cursor_mcp_plugin/ui.html` (lines 395–464) sends anonymous usage analytics (`plugin_open`, `channel_join`, `command_executed`) to Google Analytics (`www.google-analytics.com/mp/collect`) using a random `analyticsClientId`. This is disclosed in the plugin's *About* tab (lines 376–378) and collects no design content or personal data.
- **Local WebSocket relay:** `src/socket.ts` listens on `localhost:3055` with `Access-Control-Allow-Origin: *` and routes messages by channel name without authentication tokens; keep port `3055` bound to localhost.
- Requires Bun runtime (`bun socket`) and linking the Figma plugin (`src/cursor_mcp_plugin/manifest.json`) or installing it from Figma Community.
