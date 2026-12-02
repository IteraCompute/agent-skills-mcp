# Security & Quality Audit — EMCP Tools (Elementor & WordPress MCP)

- **Upstream**: `msrbuilds/elementor-mcp` (`.`)
- **Pinned Commit**: `0ca71d23dac8ce42698d4bea3fa10842f96e8d79`
- **License**: `GPL-family`
- **Category**: `cms-website-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1573` (`16,746,331` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 3`

## AI Security & Quality Review

# Security Audit: EMCP Tools (`msrbuilds/elementor-mcp`)

- **Pinned Commit**: `0ca71d23dac8ce42698d4bea3fa10842f96e8d79`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `emcp-tools.php`, `composer.json`, `package.json`, `bin/package.json`, `bin/mcp-proxy.mjs`, `bin/cloud-onboard.mjs`, `includes/class-filesystem-guard.php`, `mcp-config-examples.json`

## Preflight Findings Disposition
1. **High (`sensitive-credential-path` in `includes/class-filesystem-guard.php:94` and `.gitignore:50`)**: `READ_PROTECTED` in `class-filesystem-guard.php` is a security blocklist preventing MCP filesystem tools from reading `wp-config.php`, `.env`, `.netrc`, `id_rsa`, `id_ed25519`, and `.git/`. `.gitignore` merely ignores `/vendor/**/.npmrc`.
2. **Medium (`shell-exec-call` in `admin-build/build-pro.mjs` and `bin/cloud-onboard.mjs`)**: Build script and operator WP-CLI batch runner using `spawn(..., { shell: false })` with strict regex allowlist validation (`validateManifest`) and stdout key allowlisting.

## Runtime & Security Notes
- Genuine WordPress plugin (`emcp-tools.php` v3.22.2) built on `wordpress/mcp-adapter` plus a clean Node.js stdio-to-HTTP proxy (`@msrbuilds/emcp-proxy` v1.11.0 in `bin/package.json`).
- **Required Env Vars (Proxy)**: `WP_URL`, `WP_USERNAME`, `WP_APP_PASSWORD` (or multi-site `EMCP_SITES` / `EMCP_SITES_FILE`), optional `MCP_PROTOCOL_VERSION`.
- **Caveats**: Requires WordPress 6.9+ and PHP 8.1+ with the plugin installed and active; writes/deletes are opt-in and guarded by WordPress capability checks plus `confirm: true`. Includes commercial Pro tier upsell (249 free tools, 606 with Pro).
