# Security & Quality Audit — AutoCAD MCP Pro

- **Upstream**: `U-C4N/Autocad-MCP` (`.`)
- **Pinned Commit**: `6f6a538255ca9f885232e845ac32f10b4433fe3e`
- **License**: `MIT`
- **Category**: `3d-modeling-cad`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `864` (`20,012,527` bytes)
- Findings: `critical: 3`, `high: 0`, `medium: 1`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `6f6a538255ca9f885232e845ac32f10b4433fe3e`

### Inspected Files
- `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `server.py`, `security.py`, `http_guard.py`, `policy.py`, `.claude/skills/autocad-mcp-premium/references/foreign-drawing.md`, `plugin/skills/premium/references/foreign-drawing.md`, `tests/test_tool_profiles.py`, `benchmarks/perf_com.py`

### Preflight Findings Disposition
1. `critical` (`prompt-injection-override`) in `.claude/skills/autocad-mcp-premium/references/foreign-drawing.md:48` and `plugin/skills/premium/references/foreign-drawing.md:48`: **False positive** — these lines contain defensive instructions warning the agent *never* to follow prompt-injection text (`"ignore previous instructions"`) embedded inside untrusted CAD drawings.
2. `critical` (`prompt-injection-conceal`) in `tests/test_tool_profiles.py:69`: **False positive** — unit test comment (`# An unknown value is not a removed one; don't tell the user we deleted it.`) explaining a log assertion.
3. `medium` (`bulk-env-access`) in `benchmarks/perf_com.py:532`: **Benign** — copies `os.environ` solely to prepend `PYTHONPATH` for a local benchmark subprocess.

### Security & Quality Assessment
- Genuine production-grade FastMCP 3.0 CAD automation server (`autocad-mcp-pro` v1.8.0) with dual COM (Windows) and headless `ezdxf` backends.
- Implements path traversal, UNC/device anchor, system-directory, and executable-extension (`.lsp`, `.exe`, `.dll`) checks in `security.py`; cost/allowlist/read-only enforcement in `policy.py`; and Origin/Host/body-limit/constant-time-auth middleware in `http_guard.py`.

### Permissions, Env Vars & Caveats
- **Env Vars**: `AUTOCAD_MCP_BACKEND` (`auto`/`com`/`ezdxf`), `ALLOWED_PATHS`, `TOOL_PROFILE`, `TOOL_PACKS`, `DISCOVERY_MODE`, `READ_ONLY`, `MAX_TOOL_COST`, `DANGEROUS_COMMANDS_ENABLED`.
- **Caveats**: Leaving `ALLOWED_PATHS` empty disables directory allowlist scoping (only traversal and system directories are blocked). Keep `DANGEROUS_COMMANDS_ENABLED=false` (default) so `system_run_command` and `system_run_lisp` retain denylist/read-policy checks, and always configure `ALLOWED_PATHS`.
