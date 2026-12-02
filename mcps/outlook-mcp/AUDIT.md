# Security & Quality Audit — Outlook / M365 MCP Server

- **Upstream**: `ryaker/outlook-mcp` (`.`)
- **Pinned Commit**: `95d6ff2d248903c086f17782c2de28e16016e6aa`
- **License**: `NOASSERTION`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `76` (`731,722` bytes)
- Findings: `critical: 6`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `95d6ff2d248903c086f17782c2de28e16016e6aa`

### Inspected Files
- `package.json` (`m365-mcp`, v`2.0.0`), `.env.example`, `README.md`
- `index.js`, `config.js`, `outlook-auth-server.js`, `auth/token-manager.js`, `auth/tools.js`, `utils/graph-api.js`, `email/send.js`
- `test/utils/html-sanitizer.test.js`

### Preflight Findings Disposition
- `prompt-injection-override` (6 critical findings in `test/utils/html-sanitizer.test.js` lines 17, 21, 87, 90, 265, 274): Verified false positives. These are defensive security unit tests asserting that `sanitizeHtmlToText` strips hidden CSS (`display:none`), `<style>` comments, and hidden image `alt` injection strings from incoming HTML emails.

### Required Permissions & Env Vars
- Azure AD App Registration with Microsoft Graph delegated permissions (`User.Read`, `Mail.Read`, `Mail.ReadWrite`, `Mail.Send`, `Calendars.Read`, `Calendars.ReadWrite`, `Files.Read`, `Files.ReadWrite`, `offline_access`).
- `OUTLOOK_CLIENT_ID`, `OUTLOOK_CLIENT_SECRET` (used by `config.js`), and `MS_CLIENT_ID`, `MS_CLIENT_SECRET`, `MS_TENANT_ID` (used by `outlook-auth-server.js`), plus optional `USE_TEST_MODE`.

### Caveats
- Requires local `npm install` and running `npm run auth-server` on `localhost:3333` to populate `~/.outlook-mcp-tokens.json` (written with mode `0o600`).
- Env variable naming splits between `OUTLOOK_CLIENT_*` (`config.js`) and `MS_CLIENT_*` (`outlook-auth-server.js`).
- Repo `license_spdx` reports `NOASSERTION` while `package.json` specifies `MIT`.
