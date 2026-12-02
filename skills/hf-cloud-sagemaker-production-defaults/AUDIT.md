# Security & Quality Audit — SageMaker Production Defaults

- **Upstream**: `huggingface/skills` (`skills/hf-cloud-sagemaker-production-defaults`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`106,676` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `hf-cloud-sagemaker-production-defaults` (`huggingface/skills`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `references/deployment-template.md`
- `scripts/_common.py`
- `scripts/deploy.py`
- `scripts/deploy_async.py`
- `scripts/deploy_ic.py`
- `scripts/invoke_endpoint.py`
- `scripts/teardown.py`

### Preflight & Security Disposition
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Code & Instruction Review**: Scripts use `boto3` and `aws` CLI cleanly (list-arg `subprocess.run`, no `shell=True`) to provision SageMaker models, endpoint configs, real-time/inference-component/async endpoints, Application Auto Scaling policies, and CloudWatch alarms. `SKILL.md` recommends pre-staging pinned weights in S3 (`/opt/ml/model`) and keeping `SM_VLLM_TRUST_REMOTE_CODE=false`. Data capture is off by default. `invoke_endpoint.py` strips UTF-8 BOMs and cleans temporary files in `finally`. `teardown.py` deletes created resources in safe dependency order without touching IAM roles or S3 model artifacts.

### Required Permissions & Caveats
- **Permissions / Env**: Requires `boto3` and AWS CLI credentials with `sts:GetCallerIdentity`, `sagemaker:*` endpoint/model/component permissions, `application-autoscaling:*`, `cloudwatch:PutMetricAlarm`/`DescribeAlarms`/`DeleteAlarms`, `iam:PassRole`, and optional `logs:*`/`sagemaker:InvokeEndpoint`. Optional model env vars such as `HUGGING_FACE_HUB_TOKEN` for gated models.
- **Caveats**: Provisioned SageMaker endpoints incur ongoing AWS compute charges until torn down with `scripts/teardown.py`.
