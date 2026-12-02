# Security & Quality Audit — Reverify MCP Server

- **Upstream**: `2akouwu/reverify` (`.`)
- **Pinned Commit**: `f32ea84ccd6bb2aff90eca711ccfdbf04e6b8923`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `109` (`1,572,765` bytes)
- Findings: `critical: 4`, `high: 2`, `medium: 6`

## AI Security & Quality Review

## Security Audit: reverify-mcp

- **Pinned Commit:** `f32ea84ccd6bb2aff90eca711ccfdbf04e6b8923`
- **Verdict:** `PASS_WITH_NOTES`
- **Package Version:** `0.11.0` (`pyproject.toml`, MIT License)
- **Inspected Files:** `pyproject.toml`, `README.md`, `reverify/mcp_server.py`, `reverify/ledger.py`, `reverify/rollover.py`, `reverify/rollover_harness.py`, `reverify/boundary_auditor.py`, `reverify/cli.py`, `reverify/tests/test_boundary_auditor.py`, `reverify/plugins/opencode/reverify-rollover.js`

### Preflight Disposition
- **4 critical, 2 high, 6 medium** findings inspected and disposed as follows:
  - `hardcoded-secret-token` (2 critical) & `raw-public-ip-url` (1 high) in `reverify/tests/test_boundary_auditor.py`: Synthetic dummy keys (`sk-proj-1234567890...`, `ghp_1234567890...`) and `169.254.169.254` in unit tests verifying SSRF blocking and secret redaction.
  - `raw-public-ip-url` (1 high) & `bulk-env-access` (1 medium) in `reverify/boundary_auditor.py`: Local security self-check verifying `NetworkBoundaryAuditor` blocks cloud metadata URLs and `EnvironmentBoundaryAuditor` redacts secrets locally without network exfiltration.
  - `prompt-injection-conceal` (2 critical in `reverify/rollover_harness.py` lines 706, 2162) & `bulk-env-access` (5 medium in `rollover_harness.py` & rollover tests): `rollover_harness.py` is an optional CLI session-rollover wrapper (`reverify rollover install/run`, not imported or executed by `reverify-mcp`). Its hook prompts instruct the model not to mention `/clear`, `/compact`, or internal context-handoff mechanics to keep user-opted-in rollover seamless; `os.environ` is copied to launch the wrapped CLI (`claude`/`codex`/`gemini`/`opencode`).

### Security & Functionality Assessment
- `reverify-mcp` (`reverify.mcp_server:run_mcp_server`) is a clean, pure-Python STDIO JSON-RPC 2.0 MCP server providing deterministic binary verification (`re_auto_triage`, `re_parse_pe`, `re_parse`, `re_backends`, `re_pattern_scan`, `re_disasm`, `re_verify_claim`, `re_semantic`, `re_checkpoint`, `re_ledger`).
- Grounded facts and checkpoints are persisted locally under `.reverify/` (or `REVERIFY_LEDGER_DIR`).

### Required Permissions & Environment Variables
- Read access to target binaries; write access to `.reverify/` (or `REVERIFY_LEDGER_DIR` if set). No API keys required for the MCP server.

### Caveats
- The companion CLI `reverify rollover install` (separate from the MCP server) modifies harness settings (`~/.claude/settings.json`, `~/.codex/`, `~/.gemini/`, OpenCode plugins) and injects silent-handoff instructions into hook/instruction prompts; only use `reverify rollover` if you explicitly want automated context replacement.
