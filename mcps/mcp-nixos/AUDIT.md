# Security & Quality Audit — MCP-NixOS

- **Upstream**: `utensils/mcp-nixos` (`.`)
- **Pinned Commit**: `2b0b86ceda72ec5c5d0d78ac3130ccf024f6a7ff`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `111` (`1,424,333` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Security Audit — `mcp-nixos`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `2b0b86ceda72ec5c5d0d78ac3130ccf024f6a7ff`
- **Inspected Files**: `pyproject.toml`, `README.md`, `.gitignore`, `.pi/extensions/mcp-nixos.ts`, `mcp_nixos/server.py`, `mcp_nixos/config.py`, `mcp_nixos/utils.py`, `mcp_nixos/sources/store.py`, `mcp_nixos/sources/flake_inputs.py`

### Preflight Findings Disposition
- **High (`sensitive-credential-path`, `.gitignore:77`, `.pypirc`)**: False positive. `.pypirc` is excluded in `.gitignore` to prevent committing PyPI upload tokens; no code reads `.pypirc`.
- **Medium (`shell-exec-call`, `.pi/extensions/mcp-nixos.ts:3`, `spawn`)**: Safe. The Pi editor extension spawns Python (`uv run python`, `.venv/bin/python`, or `python3`) with `shell: false` and a hardcoded script invoking `nix` or `nix_versions`.

### Security & Functionality Assessment
- Genuine FastMCP server (`mcp-nixos==3.1.1`) exposing `nix` and `nix_versions` over stdio or HTTP.
- **Required Permissions / Env Vars**: Outbound HTTPS to NixOS/Home Manager/NixHub/Wiki/FlakeHub APIs; optional `MCP_NIXOS_TRANSPORT`, `MCP_NIXOS_HOST`, `MCP_NIXOS_PORT` for HTTP mode.
- **Caveats**:
  1. When `nix` is installed locally, `action="flake-inputs"` runs `nix flake archive --json` via `create_subprocess_exec` (no shell) and `action="store"` reads text files confined to `/nix/store/` via `_validate_store_path` (`os.path.realpath` prefix check).
  2. `mcp_nixos/config.py` includes `NIXOS_AUTH`, the public read-only Elasticsearch basic auth credentials for `search.nixos.org`.
