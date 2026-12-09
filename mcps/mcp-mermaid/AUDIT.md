# Security & Quality Audit — MCP Mermaid

- **Upstream**: `hustcc/mcp-mermaid`
- **Pinned Commit**: `13497062a98061295ed2f7546612bd6d235219eb`
- **Package Version**: `0.4.1` (`mcp-mermaid` on npm)
- **License**: `MIT`
- **Category**: `diagramming-technical-visuals`
- **Audit Date**: `2026-12-09`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `31` (`40,965` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`, `info: 0`
  - `[HIGH] npm-lifecycle-hook` (`package.json:16`): `postinstall: playwright install --with-deps chromium` — installs Playwright's Chromium binary required by `mermaid-isomorphic` for local rendering.
  - `[HIGH] npm-lifecycle-hook` (`package.json:14`): `prepare: husky && npm run build` — development-only hook (not executed when installing the published npm tarball).

## AI Security & Quality Review

- **Inspected Files (100% of `src/` + manifests)**:
  - `LICENSE` (MIT), `package.json`, `README.md`
  - `src/index.ts`, `src/server.ts`, `src/tools/index.ts`
  - `src/utils/render.ts`, `src/utils/mermaidUrl.ts`, `src/utils/logger.ts`, `src/utils/retry.ts`, `src/utils/schema.ts`
  - `src/services/stdio.ts`, `src/services/sse.ts`, `src/services/streamable.ts`
- **Security & Architecture Review**:
  - **Zero telemetry and zero credential access**: No environment variables, tokens, or unrelated local files are read. No external network calls are made during diagram rendering (`mermaid-isomorphic` renders inside local headless Chromium).
  - **Bounded file writes**: `outputType: "file"` writes only a server-generated filename (`mermaid-<timestamp>-<rand>.png`) inside `process.cwd()` (no user-controlled path parameter). `src/utils/render.ts` writes `svg { background: ${backgroundColor}; }` to `os.tmpdir()/mermaid-tmp-css.css` for Playwright rendering.
  - **Public URL encoding**: `outputType: "svg_url"` and `"png_url"` deflate the Mermaid code locally in `src/utils/mermaidUrl.ts` and return a `https://mermaid.ink/...` URL string. The server does not upload the diagram itself, but opening the URL sends the encoded diagram to `mermaid.ink`.
- **Caveats**:
  - `postinstall` executes `playwright install --with-deps chromium`, which downloads Chromium and attempts system dependency installation on Linux.
  - Optional `--transport sse` and `--transport streamable` HTTP endpoints lack authentication and configure `cors({ origin: "*" })`; stick to default `stdio` transport or bind strictly to `--host 127.0.0.1`.
  - `src/server.ts:69` calls `Logger.info` (`console.log`), which writes an informational line to stdout during tool execution.
