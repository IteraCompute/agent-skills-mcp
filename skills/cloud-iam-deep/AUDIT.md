# Security & Quality Audit — Cloud IAM Deep Assessment

- **Upstream**: `elementalsouls/Claude-BugHunter` (`skills/cloud-iam-deep`)
- **Pinned Commit**: `9fe0cb8964200088444562b40e57e8b020387df4`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`25,564` bytes)
- Findings: `critical: 0`, `high: 8`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `9fe0cb8964200088444562b40e57e8b020387df4`
- **Inspected Files**: `SKILL.md` (521 lines, 25,564 bytes; no bundled scripts).
- **Preflight Findings**: 8 `high` (`raw-public-ip-url`) findings at lines 158, 161, 165, 167, 207, 209, 217, and 221. Inspection confirms all 8 are Markdown bash code examples querying the link-local cloud Instance Metadata Service (`http://169.254.169.254/...`) for AWS IMDSv1/v2 and Azure Managed Identity SSRF verification—not public C2 IPs or exfiltration beacons.
- **Security & Quality Review**: No prompt injection, hidden directives, or unauthorized data exfiltration. Explicitly warns against destructive IAM writes/deletes, out-of-SOW pivoting, and testing non-test accounts, and mandates cleanup/IoC documentation.
- **Required Permissions / Env**: Cloud CLIs (`aws`, `az`, `gcloud`, `kubectl`) and temporary test/discovered engagement credentials (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `TOKEN`) used strictly within authorized scope.
- **Caveats**: Cloud IAM/IMDS/Cognito probing must only be performed with explicit written authorization and SOW approval; read-only validation (`sts get-caller-identity`) is emphasized prior to documenting privilege paths.
