# Security & Quality Audit — Offensive Kubernetes Cluster Attacks

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/container/offensive-k8s-attacks`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing-red-team`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`28,297` bytes)
- Findings: `critical: 0`, `high: 21`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530` (`SnailSploit/Claude-Red`)
- **Inspected Files**: `SKILL.md` (808 lines, 28,297 bytes; pure Markdown, no scripts or hooks).
- **Preflight Disposition**: 21 high findings: 2 `sensitive-credential-path` (`SKILL.md:294, 348`, referencing `/proc/1/root/etc/shadow` and `/host/etc/shadow` in `hostPID`/`hostPath` escape examples) and 19 `raw-public-ip-url` targeting `169.254.169.254` (link-local RFC 3927 cloud IMDS across EKS/GKE/AKS examples, not public IP beacons). Line 699 uses placeholder `attacker.com` in a DNS exfiltration example. Includes MITRE ATT&CK mappings and a comprehensive `Detection / Defender View` section.
- **Required Permissions / Env Vars**: None required by the skill itself; manual assessment uses `kubectl`, `etcdctl`, or cluster assessment tools within an authorized cluster.
- **Caveats**: Dual-use offensive Kubernetes methodology covering privilege escalation, secret extraction, and DaemonSet persistence; restrict to authorized penetration testing and cluster hardening audits.
