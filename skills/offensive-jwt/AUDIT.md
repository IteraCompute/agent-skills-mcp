# Security & Quality Audit — Offensive JWT Testing

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/auth/offensive-jwt`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`11,644` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files:** `SKILL.md` (280 lines, 11,644 bytes; no scripts or manifests present)

### Preflight Findings Disposition
- **Preflight Findings:** `0` critical, `0` high, `0` medium, `0` info. No suspicious URLs, obfuscated code, or unexpected entrypoints found during manual inspection.

### Security & Quality Assessment
- Pure documentation skill providing a structured JWT attack checklist (`alg:none`, RS256→HS256 confusion, `kid`/`jku`/`jwk`/`x5u` injection, JWKS cache poisoning, HMAC brute-force/timing checks, mobile storage review) alongside concrete remediation guidance (PASETO, Macaroons, DPoP/mTLS).
- No prompt injection, hidden instructions, instruction overrides, or covert exfiltration behaviors. All hostnames and package names in examples are placeholders (`https://target/api`, `https://api.target/resource`, `https://attacker.com/jwks.json`, `com.target.app`).

### Permissions, Environment Variables & Caveats
- **Permissions / Env Vars:** None required. Manual examples reference external utilities (`jwt_tool.py`, `curl`, `adb`, `idevicebackup2`, Burp Suite) if executed by an operator.
- **Caveats:** Dual-use offensive authentication testing checklist; use strictly within authorized security assessments.
