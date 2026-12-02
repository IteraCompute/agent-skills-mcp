# Security & Quality Audit — MCP Documentation Server

- **Upstream**: `andrea9293/mcp-documentation-server` (`.`)
- **Pinned Commit**: `9a75899000ad0e77ba30ef28f471c7ae8d71fafb`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `32` (`623,900` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `9a75899000ad0e77ba30ef28f471c7ae8d71fafb`
- **Inspected Files**: `package.json`, `server.json`, `src/server.ts`, `src/web-server.ts`, `src/document-manager.ts`, `src/gemini-search-service.ts`, `test-mcp.js`, `skills/documentation-server/SKILL.md`, `README.md`.
- **Preflight Findings Disposition**:
  - `npm-lifecycle-hook` (`package.json` `"prepare": "npm run build"`): Benign TypeScript build script (`tsc && shx chmod +x dist/*.js && shx cp -r src/public dist/public`); no remote download or obfuscated code.
  - `shell-exec-call` (`test-mcp.js` line 6): Integration test helper spawning `node dist/server.js` over stdio; not shipped in runtime `dist/`.
- **Permissions & Env Vars**: Reads/writes local knowledge base files under `MCP_BASE_DIR` (defaults to `~/.mcp-documentation-server`). All env vars are optional: `MCP_EMBEDDING_MODEL`, `START_WEB_UI` (default `true`, binds Express UI/REST API on `127.0.0.1:3080`), `WEB_HOST`, `WEB_PORT`, and `GEMINI_API_KEY`.
- **Caveats**: `server.json` still lists `1.15.1` while `package.json` is `1.15.3`. By default `START_WEB_UI` starts an unauthenticated local HTTP server on `127.0.0.1:3080`; set `START_WEB_UI=false` if unwanted. Providing `GEMINI_API_KEY` enables `search_documents_with_ai`, which uploads original document files to the Google Gemini File API.
