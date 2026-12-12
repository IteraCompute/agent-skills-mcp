# Security & Quality Audit — Email Domain Security

- **Upstream**: `elementalsouls/Claude-OSINT` (`skills/email-domain-security`)
- **Pinned Commit**: `c359ec1b44d01d324ba98698277e96ccbcd3e890`
- **License**: `MIT`
- **Category**: `osint-global-intelligence`
- **Audit Date**: `2026-12-12`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned (sub-directory): `2` (`53,103` bytes), plus root `LICENSE` (`1,069` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `c359ec1b44d01d324ba98698277e96ccbcd3e890` (`elementalsouls/Claude-OSINT`, MIT)

### Inspected Files
- `SKILL.md` (608 lines) — passive SPF/DMARC composite spoofability decision tree, RFC 7208 §4.6.4 10-lookup / 2-void-lookup rules, transient-vs-NXDOMAIN discipline, and embedded stdlib-only Python `spf_lookup_count.py` helper (`§10`).
- `README.md` (78 lines) — overview, trigger reference, and loading guide.
- `LICENSE` (21 lines) — upstream MIT license.

### Findings & Security Disposition
- **Preflight findings:** `0` critical, `0` high, `0` medium, `0` info on the vendored skill directory. (Sibling `offensive-osint` and repo-level test fixtures in the upstream monorepo contain `AKIAIOSFODNN7EXAMPLE` test strings and were not vendored.)
- **Content & code review:** Strictly passive DNS TXT inspection and reasoning. Explicitly forbids sending spoofed test mail, running SMTP `RCPT TO`/`MAIL FROM` probes, or registering third-party domains (`§5`, `§14`). The embedded `spf_lookup_count.py` helper uses only Python standard library modules and invokes `dig +noall +answer +comments TXT <name>` with an 8-second timeout and no shell interpolation (`shell=False`).
- **Required permissions / env vars:** Public DNS resolution (`dig` or `Resolve-DnsName` / `nslookup`); no API keys, credentials, or privileged access required.
- **Caveats:** Designed for authorized domain posture assessments and security audits; passive verdicts cap at `FIRM` confidence and must not be represented as proof of delivery without separate authorized verification.
