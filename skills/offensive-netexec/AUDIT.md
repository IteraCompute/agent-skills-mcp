# Security & Quality Audit — Offensive NetExec

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/active-directory/offensive-netexec`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`25,496` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **Inspected Files**: `SKILL.md` (1 file, 25,496 bytes).
- **Preflight Findings**: None (`0` critical/high/medium/info).
- **Permissions / Env Vars**: None required by the skill itself (documents `KRB5CCNAME` and `~/.nxc/nxc.conf` for NetExec CLI usage). No executable scripts or hidden telemetry.
- **Caveats**: Dual-use CLI reference covering password spraying, SMB/LDAP/WinRM/MSSQL/SSH/RDP exploitation, and SAM/LSA/NTDS/DPAPI credential dumping. Restrict use strictly to authorized security assessments and lab environments.
