# Security & Quality Audit — SageMaker Serving Image Selection

- **Upstream**: `huggingface/skills` (`skills/hf-cloud-serving-image-selection`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`34,644` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `hf-cloud-serving-image-selection` (`huggingface/skills`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `references/model-to-image.md`
- `scripts/mirror_image.py`

### Preflight & Security Disposition
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Code & Instruction Review**: Guidance maps Hugging Face model families (LLMs, multimodal, embeddings, encoder/generative rerankers, diffusion) to AWS Deep Learning Containers from AWS's official catalog, flags required `InferenceAmiVersion` for CUDA 13+, documents known NCCL defects in GPU PyTorch inference images, and defaults `SM_VLLM_TRUST_REMOTE_CODE=false`. `scripts/mirror_image.py` refuses untagged `:latest` URIs, authenticates Docker to `public.ecr.aws` and private ECR via `--password-stdin`, creates the private ECR repo with `scanOnPush=true` if absent, and pushes the mirrored tag.

### Required Permissions & Caveats
- **Permissions / Env**: Running `mirror_image.py` requires a local Docker daemon, `aws` CLI, `AWS_REGION`/`AWS_DEFAULT_REGION` (or configured profile region), and IAM permissions for `sts:GetCallerIdentity`, `ecr-public:GetAuthorizationToken`, and `ecr:*` repository/image push actions. Optional `HUGGING_FACE_HUB_TOKEN` or `HF_TOKEN` when configuring gated model containers.
- **Caveats**: `mirror_image.py` explicitly calls `ecr-public get-login-password`, so mirroring non-ECR registries (such as `ghcr.io` mentioned as a TEI fallback) requires existing Docker registry auth or manual pull.
