# Security & Quality Audit — SageMaker Deployment Planner

- **Upstream**: `huggingface/skills` (`skills/hf-cloud-sagemaker-deployment-planner`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`8,710` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `hf-cloud-sagemaker-deployment-planner` (`huggingface/skills`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`

### Preflight & Security Disposition
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Content Review**: Pure guidance skill coordinating SageMaker deployment discovery and pathway selection (real-time, inference-component scale-to-zero, serverless, async, batch transform, Bedrock Custom Model Import). Explicitly instructs checking endpoint quotas before recommending instances and obtaining user confirmation prior to creating billable AWS resources. No prompt injection, secret access, or unsafe commands.

### Required Permissions & Caveats
- **Permissions / Env**: Uses existing AWS CLI credentials if running the documented read-only `aws service-quotas list-service-quotas` check (`servicequotas:ListServiceQuotas`).
- **Caveats**: References sibling `hf-cloud-*` skills for execution (`hf-cloud-aws-context-discovery`, `hf-cloud-python-env-setup`, `hf-cloud-sagemaker-iam-preflight`, `hf-cloud-serving-image-selection`, `hf-cloud-sagemaker-production-defaults`).
