# Security & Quality Audit — Offensive Active Directory

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/active-directory/offensive-active-directory`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`14,275` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files**: `SKILL.md` (1 file, 14,275 bytes).
- **Preflight Findings**: None (`0` critical/high/medium/info).
- **Permissions / Env Vars**: None; no executable scripts, hooks, or hidden exfiltration.
- **Caveats**: Dual-use offensive security documentation covering AD enumeration, credential harvesting (Kerberoasting/LSASS/relay), ADCS ESC1–ESC15, Golden/Diamond Tickets, and Defender for Identity evasion. Must only be used within explicitly authorized penetration testing or red-team engagements.
