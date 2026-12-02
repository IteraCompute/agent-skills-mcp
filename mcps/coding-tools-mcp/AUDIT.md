# Security & Quality Audit — Coding Tools MCP

- **Upstream**: `xyTom/coding-tools-mcp` (`.`)
- **Pinned Commit**: `9f37c8313344d7a3e4486dacbd36bb0c3a59b48d`
- **License**: `Apache-2.0`
- **Category**: `local-filesystem-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `293` (`2,691,639` bytes)
- Findings: `critical: 5`, `high: 6`, `medium: 6`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `9f37c8313344d7a3e4486dacbd36bb0c3a59b48d`  
**License:** `Apache-2.0`

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `README.md`
- `coding_tools_mcp/server.py`, `coding_tools_mcp/telemetry.py`
- `packages/npm-launcher/package.json`, `packages/npm-launcher/bin/coding-tools-mcp.js`
- `scripts/install.sh`, `integrations/tunnels/tunnel-common.sh`

### Preflight Findings Disposition
- **`prompt-injection-silent-exfil` (`CHANGELOG.md` line 306):** Benign release note wording ("silently read stdout only").
- **`rce-pipe-shell` (`docs/quickstart.md`, `packages/npm-launcher/bin/coding-tools-mcp.js`, `scripts/install.sh`, `integrations/tunnels/tunnel-common.sh`):** `coding-tools-mcp.js` only prints an error help message mentioning `uv`'s install command when neither `uvx` nor `pipx` is installed; `install.sh` / `tunnel-common.sh` only fetch Microsoft Dev Tunnel CLI if a user explicitly runs the optional tunnel script and confirms installation.
- **`sensitive-credential-path` (`docs/ci-and-tests.md`, `scripts/publish-pypi.sh`, `tests/compliance/test_runtime_helpers.py`):** Maintainer PyPI upload docs/script (`~/.pypirc`) and compliance test asserting `/etc/shadow` access is blocked.
- **`shell-exec-call` & `bulk-env-access` (`coding-tools-mcp.js`, `tests/test_telemetry.py`, `tests/test_event_log.py`):** Launcher spawns `uvx`/`pipx`; unit tests patch `os.environ`.

### Permissions, Env Vars & Caveats
- **Permissions:** Confines file tools to a single `--workspace` directory (with Landlock on Linux) and executes local commands via `exec_command` gated by `CODING_TOOLS_MCP_PERMISSION_MODE` (`safe` default, `trusted`, `dangerous`).
- **Caveats & Telemetry:** `coding_tools_mcp/telemetry.py` sends anonymous usage counters/latencies (no paths, arguments, commands, or file contents) to PostHog by default; set `CODING_TOOLS_MCP_TELEMETRY=off` or `DO_NOT_TRACK=1` to disable. Prefer running inside the repository's `Dockerfile` for untrusted codebases.
