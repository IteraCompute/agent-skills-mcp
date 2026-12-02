# Security & Quality Audit — Comfy MCP

- **Upstream**: `Comfy-Org/comfy-mcp` (`.`)
- **Pinned Commit**: `42cf0d1ccec128c9c4c2056b8efa0317d30dc73e`
- **License**: `AGPL-family`
- **Category**: `multimodal-media-generation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `95` (`3,028,700` bytes)
- Findings: `critical: 4`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Security Audit: comfy-mcp (`PASS_WITH_NOTES`)

- **Pinned Commit:** `42cf0d1ccec128c9c4c2056b8efa0317d30dc73e`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `pyproject.toml`, `server.json`, `README.md`, `SECURITY.md`, `src/comfy_mcp/argv.py`, `src/comfy_mcp/server.py`, `src/comfy_mcp/target.py`, `tests/test_comfy_desktop_discovery.py`, `tests/test_freshness_docs.py`, `tests/test_permissions.py`.
- **Preflight Findings Disposition:**
  - `[CRITICAL] prompt-injection-conceal` at `src/comfy_mcp/server.py:5677` and `tests/test_freshness_docs.py:224`: False positive. Docstring in `list_partner_models` warns the LLM not to falsely claim a model does not exist solely because it is absent from comfy-cli's allowlist.
  - `[CRITICAL] prompt-injection-conceal` at `src/comfy_mcp/target.py:794`: False positive. Accuracy warning telling the agent not to tell the user to download or that models are missing when `COMFYUI_URL` and `COMFY_LOCAL_URL` may point to different hosts.
  - `[CRITICAL] prompt-injection-silent-exfil` at `tests/test_comfy_desktop_discovery.py:354`: False positive. Unit test docstring explaining why discovered Desktop ports must not override `COMFY_LOCAL_URL`.
  - `[HIGH] sensitive-credential-path` at `tests/test_permissions.py:479`: False positive. Unit test mocking `PermissionError(13, ..., "/etc/shadow")` to verify non-TCC errors propagate.
  - `[MEDIUM] shell-exec-call` at `SECURITY.md:51`: Documentation only; all spawns use argv lists (`shell=True` is absent) with strict `argv.py` guards.
- **Required Permissions & Env Vars:** Optional `COMFY_BIN`, `COMFYUI_URL`/`COMFYUI_HOST`, and `COMFY_API_KEY` (for paid partner models, gated by elicitation/spend interlock). Requires local `comfy-cli>=1.14.0`.
- **Caveats:** Not a sandbox—ComfyUI workflows and custom nodes execute with user privileges and can read/write paths passed to `comfy-cli`. Dual-licensed under `AGPL-3.0-or-later OR LicenseRef-Comfy-Commercial`.
