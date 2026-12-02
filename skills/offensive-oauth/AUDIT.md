# Security & Quality Audit — Offensive OAuth Testing

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/auth/offensive-oauth`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`15,727` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files:** `SKILL.md` (369 lines, 15,727 bytes; no scripts or manifests present)

### Preflight Findings Disposition
- **Preflight Findings:** `0` critical, `0` high, `0` medium, `0` info. Manual review noted one prose mention of `http://169.254.169.254` on line 306 explaining SSRF via `redirect_uri`; it is purely descriptive text and not an executable call.

### Security & Quality Assessment
- Pure documentation skill detailing OAuth 2.0 / OIDC security testing workflows (`redirect_uri` validation, `state`/CSRF, PKCE bypass, scope elevation, token leakage, IdP confusion) plus comprehensive OAuth 2.1, FAPI 1.0/2.0, PAR, DPoP, JAR, and mTLS remediation recommendations.
- No prompt injection, hidden directives, credential theft, or unpinned remote execution. All example URLs use placeholders (`https://client-app.com/callback`).

### Permissions, Environment Variables & Caveats
- **Permissions / Env Vars:** None required. Referenced testing tools (Burp Suite, OWASP ZAP, Postman, `jwt_tool`) are optional operator tools.
- **Caveats:** Dual-use offensive security checklist intended solely for authorized bug bounty and penetration testing engagements.
