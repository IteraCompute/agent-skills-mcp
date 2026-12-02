# Security & Quality Audit — Phone Harness MCP

- **Upstream**: `phone-harness/mcp` (`.`)
- **Pinned Commit**: `88eb1cb46bf0f9dcff3e4b031e9b05f2d2b2f49e`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `45` (`669,110` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: phone-harness-mcp

- **Verdict**: `PASS`
- **Pinned Commit**: `88eb1cb46bf0f9dcff3e4b031e9b05f2d2b2f49e`
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `SECURITY.md`, `docs/self-hosting.md`, `chatgpt-plugin/mcp.json`, `src/phone_harness_mcp/cli.py`, `src/phone_harness_mcp/auth.py`, `src/phone_harness_mcp/cloud.py`, `src/phone_harness_mcp/server.py`, `src/phone_harness_mcp/phone.py`, `src/phone_harness_mcp/reservations.py`.
- **Preflight Findings Disposition**: `0` critical, `0` high, `0` medium findings.
- **Security & Architecture Review**:
  - Thin HTTPS client communicating exclusively with Phone Harness Cloud (`https://api.phone-harness.com` or `PHONE_HARNESS_CLOUD_API`) and Clerk OAuth refresh endpoint (`https://clerk.phone-harness.com`).
  - Clear credential isolation: `stdio` mode uses `PHONE_HARNESS_API_KEY`, `--api-key`, or `~/.config/phone-harness/auth.json` (from `phone-harness cloud login`); hosted HTTP mode (`--port`) ignores local machine credentials and forwards per-request `Authorization: Bearer` tokens.
  - Reservation tools (`phone_reserve`, `phone_list_reservations`, `phone_cancel_reservation`) explicitly forbid agent payment and enforce `https://checkout.stripe.com` checkout URL validation.
  - No shell execution, no credential exfiltration, and no prompt injection.
- **Required Env Vars / Permissions**: `PHONE_HARNESS_API_KEY` (optional if signed in via CLI), optional `PHONE_HARNESS_CLOUD_API`. In `stdio` mode, `phone_save_screenshot` writes PNG/JPEG files to user-specified local paths.
