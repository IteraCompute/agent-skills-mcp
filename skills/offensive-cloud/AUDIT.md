# Security & Quality Audit — Offensive Cloud Testing Methodology

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/cloud/offensive-cloud`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing-red-team`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`12,987` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530` (`SnailSploit/Claude-Red`)
- **Inspected Files**: `SKILL.md` (346 lines, 12,987 bytes; pure Markdown methodology, no bundled scripts).
- **Preflight Disposition**: 4 high findings (`raw-public-ip-url` at `SKILL.md:34, 37, 40, 138`). All four target `169.254.169.254` (link-local RFC 3927 IMDS endpoint for AWS/Azure in documented code blocks), not an external attacker IP. Placeholder identifiers like `ATTACKER_ACCT` are used in snapshot-sharing examples, and the checklist explicitly notes `Persistence demonstrated only with explicit authorization`.
- **Required Permissions / Env Vars**: None required by the skill itself; referenced CLI tools (`aws`, `az`, `gcloud`, `pacu`, `roadrecon`, `gcp_scanner`) require user-supplied authorized cloud credentials if run.
- **Caveats**: Dual-use offensive cloud assessment guide; contains IAM escalation, snapshot exfiltration, and detection-evasion notes that must only be applied within authorized engagement scopes.
