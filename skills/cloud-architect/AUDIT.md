# Security & Quality Audit — Cloud Architect

- **Upstream**: `Jeffallan/claude-skills` (`plugin/skills/cloud-architect`)
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`79,050` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `cloud-architect`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **Inspected Files**: `SKILL.md`, `references/cost.md`, `references/aws.md`, `references/multi-cloud.md`, plus pattern scan across `references/azure.md` and `references/gcp.md` (6 files, 79,050 bytes, no executable scripts).
- **Preflight Findings Disposition**: 1 high finding (`raw-public-ip-url` in `references/cost.md:113` referencing `"http://169.254.169.254/latest/meta-data/spot/termination-time"`). Inspected lines 105–121 of `references/cost.md`: this is a benign Python documentation snippet illustrating AWS EC2 Spot interruption polling via the link-local EC2 Instance Metadata Service (`169.254.169.254`), not a public IP or data exfiltration vector.
- **Permissions / Env Vars**: None required by the skill. Reference code demonstrates standard cloud CLI/IaC placeholders (`DATABASE_URL`, `S3_ENDPOINT`, `ACCESS_KEY`, `SECRET_KEY`, `CLOUD_PROVIDER`).
- **Caveats**: When implementing the Spot interruption polling example in production AWS environments, prefer IMDSv2 (session-oriented token headers) over IMDSv1.
