# Security & Quality Audit — Nextcloud MCP Server

- **Upstream**: `cbcoutinho/nextcloud-mcp-server` (`.`)
- **Pinned Commit**: `69bfe39a1054172acefdcdd05902260af1b529bd`
- **License**: `GPL-family`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `973` (`16,359,818` bytes)
- Findings: `critical: 8`, `high: 4`, `medium: 1`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `69bfe39a1054172acefdcdd05902260af1b529bd`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `nextcloud_mcp_server/cli.py`, `nextcloud_mcp_server/utils/validation.py`, `nextcloud_mcp_server/providers/bedrock.py`, `mcpb/run.sh`, `docs/bedrock-setup.md`, `docs/configuration.md`

## Preflight Findings Disposition
- **6 Critical (`rce-pipe-shell`)**: Workflow YAML comments warning against unpinned scripts, `docs/installation.md` uv docs, and `mcpb/run.sh:21` which only prints an `echo` install hint to stderr if `uvx` is missing (never executed).
- **2 Critical (`hardcoded-secret-token`)**: `docs/bedrock-setup.md` uses AWS's standard public documentation placeholder `AKIAIOSFODNN7EXAMPLE`.
- **1 Critical (`prompt-injection-silent-exfil`)**: `nextcloud_mcp_server/utils/validation.py:60` is a benign Python code comment (`# silently read as 1/0 seconds.`) explaining explicit `bool` rejection.
- **4 High**: Vendored PDF.js WASM binaries (`jbig2.wasm`, `openjpeg.wasm`) and docstring/docs referencing `~/.aws/credentials` for optional Bedrock embeddings.
- **1 Medium**: `tests/unit/_settings_isolation.py:15` isolates `os.environ` in unit tests.

## Permissions & Configuration
- **Env Vars**: `NEXTCLOUD_HOST`, `NEXTCLOUD_USERNAME`, `NEXTCLOUD_PASSWORD` (recommend dedicated Nextcloud App Password) for single-user stdio; optional `TOKEN_ENCRYPTION_KEY`, `NEXTCLOUD_OIDC_CLIENT_ID`, `NEXTCLOUD_OIDC_CLIENT_SECRET`, `DATABASE_URL` for OAuth/multi-user HTTP.
- **Caveats**: Licensed under `AGPL-3.0-only`. Use dedicated app passwords rather than account login passwords.
