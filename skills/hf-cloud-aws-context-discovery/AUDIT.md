# Security & Quality Audit — HF Cloud AWS Context Discovery

- **Upstream**: `huggingface/skills` (`skills/hf-cloud-aws-context-discovery`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`4,046` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

### Security Audit — `hf-cloud-aws-context-discovery`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`huggingface/skills`, Apache-2.0)
- **Inspected Files:** `SKILL.md` (all 74 lines; single-file skill).
- **Preflight Findings Disposition (1 high `sensitive-credential-path`):**
  - `SKILL.md:64`: Mentions `~/.aws/config` and `~/.aws/credentials` as read-only INI files when listing profiles, while explicitly recommending `aws configure list` and `aws sts get-caller-identity` first. Verified there is no credential exfiltration, no external URLs/webhooks, and no instruction to print secret keys (`aws_secret_access_key`).
- **Permissions / Env Vars:** Reads `AWS_PROFILE`, `AWS_REGION`, `AWS_DEFAULT_REGION`, local AWS CLI config, and executes `aws configure list` / `aws sts get-caller-identity`.
- **Caveats:** Although intended solely for profile/region/STS ARN discovery (e.g., before SageMaker tasks), operators should restrict agents to `aws configure list` / `~/.aws/config` and avoid reading `~/.aws/credentials` directly so static secret keys are never loaded into LLM context.
