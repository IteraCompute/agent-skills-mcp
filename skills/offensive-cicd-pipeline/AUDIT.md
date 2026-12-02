# Security & Quality Audit — Offensive CI/CD Pipeline Exploitation

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/cicd/offensive-cicd-pipeline`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing-red-team`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`20,712` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530` (`SnailSploit/Claude-Red`)
- **Inspected Files**: `SKILL.md` (519 lines, 20,712 bytes; no executable scripts or hooks).
- **Preflight Disposition**: 1 high finding (`sensitive-credential-path` at `SKILL.md:362`, `cat /home/*/.aws/credentials 2>/dev/null`). Verified inside an illustrative Azure DevOps self-hosted agent reconnaissance YAML example; not an executed payload or hidden exfiltration. Other snippets use placeholder domains (`attacker.com`, `ATTACKER_IP`) and map to MITRE ATT&CK `T1195.002`, paired with a `Detection / Defender View` section.
- **Required Permissions / Env Vars**: None required by the skill itself; user commands require authorized target repo/CI access and relevant tokens (`GITHUB_TOKEN`, `GITLAB_TOKEN`, Azure PAT) if executed manually.
- **Caveats**: Dual-use offensive methodology—must only be used during explicitly authorized penetration tests, red-team engagements, or defensive CI/CD hardening reviews.
