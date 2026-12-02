# Security & Quality Audit — MCP Kali Server

- **Upstream**: `Wh0am123/MCP-Kali-Server` (`.`)
- **Pinned Commit**: `00154c053845b2ec4c3eef49ad09dd9bb2d3b7aa`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`43,752` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit — `mcp-kali-server`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `00154c053845b2ec4c3eef49ad09dd9bb2d3b7aa`
- **Inspected Files**: `client.py`, `server.py`, `mcp-kali-server.json`, `requirements.txt`, `README.md`

### Preflight Findings Disposition
- **Critical (`prompt-injection-override`, `client.py:127`)**: False positive. Lines 118–145 of `client.py` define `SAFETY_INSTRUCTIONS` passed to `FastMCP(..., instructions=SAFETY_INSTRUCTIONS)` instructing the AI to treat scan output as untrusted data and ignore embedded adversarial text such as `"ignore previous instructions"`.

### Security & Functionality Assessment
- Genuine FastMCP stdio server (`client.py`) exposing 12 pentesting tools (`nmap_scan`, `gobuster_scan`, `dirb_scan`, `nikto_scan`, `sqlmap_scan`, `metasploit_run`, `hydra_attack`, `john_crack`, `wpscan_analyze`, `enum4linux_scan`, `server_health`, `execute_command`) backed by the Flask API in `server.py`.
- **Required Permissions / Env Vars**: Local/tunneled HTTP access to `server.py` (default `http://127.0.0.1:5000`); `server.py` honors optional `API_PORT` and `DEBUG_MODE`.
- **Security Caveats**:
  1. `server.py` has **no authentication** and executes arbitrary shell commands via `/api/command` (`shell=True`) as well as tool arguments via `shlex.split(additional_args)`.
  2. Never bind `server.py` to `0.0.0.0` on untrusted networks; keep default `--ip 127.0.0.1` and use SSH port forwarding as documented, strictly for authorized security testing/CTF labs.
