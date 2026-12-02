# Security & Quality Audit — Offensive CI/CD Secrets Extraction

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/cicd/offensive-cicd-secrets`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing-red-team`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`25,660` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530` (`SnailSploit/Claude-Red`)
- **Inspected Files**: `SKILL.md` (579 lines, 25,660 bytes; no executable scripts or install hooks).
- **Preflight Disposition**: 3 high findings (`raw-public-ip-url` at `SKILL.md:155, 178, 207`). All three target `169.254.169.254`, which is the link-local RFC 3927 cloud Instance Metadata Service (IMDS) address used in documented AWS/Azure/GCP examples—not a public IP beacon. Exfiltration examples (`attacker.com`, `exfil.attacker.com`) are explicitly labeled educational placeholders in Markdown code blocks, paired with MITRE ATT&CK `T1552` mappings and a `Detection / Defender View` section.
- **Required Permissions / Env Vars**: None required by the skill itself; manual verification requires authorized CI/CD runner or cloud CLI access (`aws`, `az`, `gcloud`, `vault`).
- **Caveats**: Dual-use offensive secrets-extraction methodology; restrict usage strictly to authorized security assessments and defensive secret-hygiene audits.
