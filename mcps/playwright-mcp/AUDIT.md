# Security & Quality Audit — Playwright MCP

- **Upstream**: `microsoft/playwright-mcp`
- **Pinned Commit**: `1c3292069e5e04b6f206734eaa64464c6fc10cea`
- **Pinned npm Package**: `@playwright/mcp@0.0.86`
- **Official Registry**: `io.github.microsoft/playwright-mcp`
- **License**: `Apache-2.0` (verified via upstream `LICENSE`, Copyright (c) Microsoft Corporation)
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py` (run against shallow clone at commit `1c3292069e5e04b6f206734eaa64464c6fc10cea`)
- Files scanned: `44` (`242,069` bytes)
- Findings: `critical: 0`, `high: 10`, `medium: 10`, `info: 0`
- **Disposition of High Findings (10/10 Benign CI Build Config)**:
  - `.dockerignore:5`, `Dockerfile:29,66`, `.azure-pipelines/publish-docker.yml:87,90,94,99,126`, `utils/docker/build.sh:16,36` — all relate exclusively to Microsoft's Docker image BuildKit `--mount=type=secret,id=npmrc` build process and `.dockerignore` exclusions. None execute at runtime when installing `@playwright/mcp`.
- **Disposition of Medium Findings (10/10 Dev & Test Scripts)**:
  - `roll.js`, `update-readme.js`, `tests/cli.spec.ts`, `tests/library.spec.ts` — maintainer release/doc helpers and Playwright test suites; excluded from published runtime entrypoint.

## Manual Code & Manifest Review

Inspected `package.json`, `server.json`, `cli.js`, `index.js`, `src/README.md`, `LICENSE`, and `README.md`:

1. **Dependencies & Install Lifecycle**: `package.json` defines zero `preinstall`/`install`/`postinstall`/`prepare` lifecycle scripts. Runtime dependencies are strictly `playwright` and `playwright-core` (`1.66.0-alpha-2026-11-18`).
2. **Runtime Entrypoints (`cli.js`, `index.js`)**: Clean, minimal Node.js wrappers (32 and 19 lines respectively) delegating MCP command handling and `createConnection` directly to `playwright-core/lib/coreBundle`.
3. **Disclosed Caveats (`PASS_WITH_NOTES`)**:
   - **Browser Automation Trust Boundary**: Granting an agent browser control allows navigating external websites and executing page actions; avoid sharing authenticated personal browser profiles and beware untrusted web content (indirect prompt injection).
   - **Upstream Implementation Location**: Per `src/README.md`, the core MCP tool implementations reside inside Microsoft's `playwright-core` package in `microsoft/playwright`, rather than inline in this wrapper repo.
   - **Pinned Version**: Our `mcp.json` pins `@playwright/mcp@0.0.86` instead of upstream README's floating `@latest`.

## Required Permissions & Environment

- Local Node.js >= 20, local browser binaries (installed via Playwright), network access for visited web pages. No external API tokens required.
