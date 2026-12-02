# Security & Quality Audit — ChatSum MCP Server

- **Upstream**: `chatmcp/mcp-server-chatsum` (`.`)
- **Pinned Commit**: `5bf9298aa095da8b4af277137f48cc468f736797`
- **License**: `NOASSERTION`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `24` (`1,905,292` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Security Audit: `chatmcp/mcp-server-chatsum` (`mcp-server-chatsum`)

- **Pinned Commit:** `5bf9298aa095da8b4af277137f48cc468f736797`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `README.md`, `src/index.ts`, `src/models/db.ts`, `src/models/chat_message.ts`, `src/services/chat_message.ts`, `src/services/tools.ts`, `chatbot/README.md`.
- **Preflight Findings Disposition:** 1 high `npm-lifecycle-hook` (`"prepare": "npm run build"`) executes `tsc && node -e "require('fs').chmodSync('build/index.js', '755')"` and is benign. 1 medium `large-non-text-asset` is `preview.png`.
- **Required Permissions / Env Vars:** Requires `CHAT_DB_PATH` pointing to a local SQLite database containing a `chat_messages` table.
- **Caveats:** `package.json` marks `"private": true`, so it must be cloned and built locally (`pnpm install && pnpm build`) rather than run via `npx`. `src/models/chat_message.ts` appends two `WHERE` clauses if both `room_names` and `talker_names` are provided simultaneously. The optional `chatbot/` companion uses `wechaty-puppet-wechat4u` RPA, which carries WeChat account-ban risk.
