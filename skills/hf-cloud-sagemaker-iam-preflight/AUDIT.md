# Security & Quality Audit — SageMaker IAM Preflight

- **Upstream**: `huggingface/skills` (`skills/hf-cloud-sagemaker-iam-preflight`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`19,472` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `hf-cloud-sagemaker-iam-preflight` (`huggingface/skills`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `references/trust-policy.json`
- `references/minimum-permissions.json`
- `scripts/check_role.py`
- `scripts/create_role.py`

### Preflight & Security Disposition
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Code & Policy Review**: `check_role.py` validates user-provided roles or discovers SageMaker execution roles ranked by `RoleLastUsed` / `CreateDate` using read-only AWS CLI calls (`sts:GetCallerIdentity`, `iam:ListRoles`, `iam:GetRole`). `create_role.py` creates a role trusting `sagemaker.amazonaws.com` and attaches the least-privilege inline policy from `minimum-permissions.json` (avoiding `AmazonSageMakerFullAccess`). All subprocess calls pass argument lists without `shell=True`.

### Required Permissions & Caveats
- **Permissions / Env**: Requires configured AWS CLI credentials (`sts:GetCallerIdentity`, `iam:ListRoles`, `iam:GetRole`; and `iam:CreateRole`, `iam:PutRolePolicy` only when running `create_role.py`).
- **Caveats**: When `create_role.py` is invoked without `<model-s3-bucket>`, the inline policy retains the `REPLACE_WITH_MODEL_BUCKET` placeholder and logs a warning to update it before deployment. `trust_allows_sagemaker` performs a JSON substring check on `AssumeRolePolicyDocument`.
