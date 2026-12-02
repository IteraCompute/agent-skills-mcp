# Security & Quality Audit — PAL MCP Server

- **Upstream**: `BeehiveInnovations/pal-mcp-server` (`.`)
- **Pinned Commit**: `7afc7c1cc96e23992c8f105f960132c657883bb1`
- **License**: `Apache-2.0`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `362` (`3,987,023` bytes)
- Findings: `critical: 12`, `high: 4`, `medium: 1`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `7afc7c1cc96e23992c8f105f960132c657883bb1`
- **Package / Version**: `pal-mcp-server` `9.8.2` (`Apache-2.0`)

## Inspected Files
- `pyproject.toml`, `README.md`, `docs/getting-started.md`
- `server.py`, `utils/env.py`, `tools/clink.py`, `run-server.sh`
- `tests/test_pii_sanitizer.py`, `simulator_tests/test_secaudit_validation.py`

## Preflight Findings Disposition
- **3x Critical (`rce-pipe-shell`)**: `run-server.sh:342` (`echo` printing pyenv install instructions), `run-server.sh:1236` (comment documenting Claude CLI install command), and `docs/getting-started.md:47` (Ollama install doc snippet). None execute `curl | sh`.
- **9x Critical (`hardcoded-secret-token`)**: `tests/test_pii_sanitizer.py` synthetic dummy key patterns (`sk-proj-abcd1234...`, `ghp_1234567890...`) used solely to unit-test `PIISanitizer`.
- **4x High (`sensitive-credential-path`)**: `tests/test_docker_security.py:102` and `tests/test_path_traversal_security.py:35,99,100` asserting that dangerous paths like `/etc/shadow` and `docker.sock` are blocked.
- **1x Medium (`shell-exec-call`)**: `simulator_tests/test_secaudit_validation.py:160` generating an intentionally vulnerable dummy Flask fixture to test `secaudit`.

## Permissions, Env Vars & Caveats
- **Env Vars**: Requires at least one provider credential (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, `XAI_API_KEY`, `AZURE_OPENAI_API_KEY`, `DIAL_API_KEY`, or `CUSTOM_API_URL` for local Ollama/vLLM). Optional `DISABLED_TOOLS`, `DEFAULT_MODEL`, `LOG_LEVEL`.
- **Caveats**: `clink` tool (`tools/clink.py`) invokes locally installed external AI CLIs (`gemini`, `codex`, `claude`) as subprocesses using presets in `conf/cli_clients/`; server writes rotating local logs under `logs/`.
