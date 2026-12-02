# Security & Quality Audit — Offensive API Security

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/api/offensive-api-security`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`20,326` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files:** `SKILL.md` (504 lines, 20,326 bytes; no scripts or manifests present)

### Preflight Findings Disposition
- **3 × `high` (`raw-public-ip-url`) at `SKILL.md` lines 252, 275, 280:** All three match `http://169.254.169.254/latest/...` (AWS link-local instance metadata IP) inside illustrative `bash`/`curl` SSRF testing snippets targeting `target.example.com`. Dismissed as benign documentation examples rather than live network callbacks or exfiltration.

### Security & Quality Assessment
- No prompt injection, hidden instructions, instruction overrides, or user-concealment directives found.
- No undisclosed credential/secret harvesting, obfuscated loaders, or external beacons (`attacker-log.example.com` and `evil.example.com` are RFC 2606 example domains inside a CSWSH PoC snippet).
- Explicitly scoped to authorized penetration testing engagements and includes a "Detection / Defender View" section.

### Permissions, Environment Variables & Caveats
- **Permissions / Env Vars:** None required to load the skill. Illustrative `curl` snippets reference user-supplied variables (`$TOKEN`, `$TOKEN_A`, `$REGULAR_USER_TOKEN`, `$EXPIRED_TOKEN`, `$PRE_PASSWORD_CHANGE_TOKEN`) and external tools (`curl`, `jq`, `grpcurl`, `websocat`, `mitmproxy`).
- **Caveats:** Dual-use offensive security testing guidance; must only be applied against targets with explicit written authorization.
