# Security & Quality Audit — kordoc MCP

- **Upstream**: `chrisryugj/kordoc` (`.`)
- **Pinned Commit**: `30e60d0514672e9ebc5b4167cbaecd048b6757ea`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1451` (`29,812,326` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 48`

## AI Security & Quality Review

## Audit Report: `kordoc-mcp`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `30e60d0514672e9ebc5b4167cbaecd048b6757ea` (`kordoc@4.25.39`)
- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/index.ts`, `src/mcp.ts`, `src/setup.ts`, `src/mcp/tools-parse.ts`, `src/shared/sandbox.ts`, `.claude/memory/activeContext.md`, `sdk/python/src/kordoc/_config.py`, plus `Select-String` credential/env audit across `src/**/*.ts`.
- **Preflight Disposition**:
  - 0 critical, 3 high (`sensitive-credential-path`, e.g., `.claude/memory/activeContext.md:173` release note referencing `~/.npmrc` for maintainer `npm publish`; `src/` contains only protective path-guard comments refusing writes to `.ssh`/`.claude`/`.config`).
  - 48 medium (`bench/*.mjs`, `scripts/*.mjs`, `src/setup.ts` using `node:child_process`, `sdk/python/src/kordoc/_config.py:71` copying `os.environ` to launch local `node dist/cli.js parse-worker`, and `demo.gif` asset). None indicate secret exfiltration.
- **Security & Permissions**: Runs locally via stdio (`npx -y kordoc@4.25.39 mcp`), enforces `ORT_DISABLE_TELEMETRY=1`, supports `KORDOC_ROOT` filesystem scoping and `KORDOC_OFFLINE=1` airgap mode, and pins `kordoc@<version>` in `setup.ts` to mitigate registry takeover.
- **Caveats**: Optional OCR/formula modes (`ocr: true`, `formula_ocr: true`, `ocr_rec: "handwriting"`) auto-download ~15–155 MB ONNX models on first use unless `KORDOC_OFFLINE=1` is set; Windows DRM COM fallback invokes local Hancom Office if enabled.
