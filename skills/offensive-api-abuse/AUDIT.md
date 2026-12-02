# Security & Quality Audit — Offensive API Abuse

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/api/offensive-api-abuse`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`22,882` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files**: `SKILL.md` (1 file, 22,882 bytes).
- **Preflight Findings**: 1 high finding (`raw-public-ip-url` at `SKILL.md:215`: `http://169.254.169.254/latest/meta-data/`). Inspected and disposed as benign documentation: line 215 is a link-local cloud IMDS IP inside a bash SSRF test-case array targeting placeholder `https://target.example.com/api/v1/webhooks`, not an active exfiltration endpoint.
- **Permissions / Env Vars**: None required by the skill (examples reference placeholder `$TOKEN`, `$JWT_TOKEN`, `$KNOWN_SECRET`). No executable scripts.
- **Caveats**: Dual-use offensive API testing guide (business logic bypass, GraphQL batching, SSRF, race conditions, JWT tampering, ReDoS/XXE) with a Defender View section; restrict strictly to authorized testing.
