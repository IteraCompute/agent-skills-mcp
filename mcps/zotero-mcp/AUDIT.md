# Security & Quality Audit — Zotero MCP

- **Upstream**: `cookjohn/zotero-mcp` (`.`)
- **Pinned Commit**: `fad02b8641fe0c04ced4d8d2038339c9c0975692`
- **License**: `MIT`
- **Category**: `academic-research-papers`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `114` (`3,017,759` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `fad02b8641fe0c04ced4d8d2038339c9c0975692`

### Inspected Files
- `README.md`, `zotero-mcp-plugin/package.json` (`1.7.0`), `zotero-mcp-plugin/scripts/init-release.js`, `zotero-mcp-plugin/src/modules/httpServer.ts`, `zotero-mcp-plugin/src/modules/clientConfigGenerator.ts`

### Preflight Findings Disposition
- **Medium (`shell-exec-call` in `zotero-mcp-plugin/scripts/init-release.js`)**: Developer release-preparation script running `git status --porcelain` and `git rev-parse --abbrev-ref HEAD`; not bundled into the Zotero `.xpi` runtime.

### Permissions, Env Vars & Caveats
- Genuine integrated Streamable HTTP MCP server inside the Zotero 7+ plugin (`http://127.0.0.1:23120/mcp` by default), exposing 32 tools for library search, PDF extraction, annotations, semantic search, and citations.
- Caveat: Cannot run standalone via `npx`/`uvx`; users must install the `zotero-mcp-plugin` (v1.7.0) `.xpi` add-on in Zotero 7+ and enable the server in preferences. Optional OpenAI/Ollama embedding settings are configured inside Zotero preferences.
