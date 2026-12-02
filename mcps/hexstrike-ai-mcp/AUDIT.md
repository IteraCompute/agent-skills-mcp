# Security & Quality Audit — HexStrike AI MCP

- **Upstream**: `0x4m4/hexstrike-ai` (`.`)
- **Pinned Commit**: `d689933ff579d839c676c82b231f8e98326c5f04`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `14` (`2,936,415` bytes)
- Findings: `critical: 1`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `d689933ff579d839c676c82b231f8e98326c5f04`
- **Version**: `6.0.0` (`MIT`)

## Inspected Files
- `hexstrike_mcp.py`, `hexstrike_server.py`, `hexstrike-ai-mcp.json`, `requirements.txt`, `README.md`

## Preflight Findings Disposition
- **1x Critical (`rce-obfuscated-eval`, `hexstrike_server.py:7289`)**: Inside `ExploitGenerator._advanced_obfuscation()`, constructs an f-string containing `exec(base64.b64decode(...))` as returned PoC text for `/api/vuln-intel/exploit-generate`; does not execute decoded payloads on the host.
- **1x High (`raw-public-ip-url`, `hexstrike_server.py:2597`)**: Static link-local cloud metadata payload string (`http://169.254.169.254/latest/meta-data/`) inside `_get_test_scenarios("ssrf")`.
- **1x Medium (`large-non-text-asset`, `assets/leaksapi-logo.png`)**: Static PNG branding asset (1,014,134 bytes).

## Permissions, Env Vars & Security Caveats
- **High Operational Risk**: `hexstrike_server.py` binds to `0.0.0.0:8888` **without authentication** and exposes `/api/command`, `/api/python/execute`, `/api/files/create|modify|delete`, and `/api/error-handling/execute-with-recovery` backed by `subprocess.Popen(..., shell=True)`. Run ONLY inside an isolated VM/container (e.g., dedicated Kali sandbox) blocked from external network access, and only against explicitly authorized targets.
- **Dependencies**: Requires Python 3.8+, `requirements.txt` packages (`flask`, `fastmcp`, `pwntools`, `angr`, `mitmproxy`, `selenium`), and separately installed security CLI tools.
- **External Requests**: `hexstrike_server.py` queries NVD (`services.nvd.nist.gov`) and GitHub APIs for CVE intelligence endpoints.
