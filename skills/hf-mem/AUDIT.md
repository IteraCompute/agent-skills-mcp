# Security & Quality Audit — Hugging Face VRAM Estimator (hf-mem)

- **Upstream**: `huggingface/skills` (`skills/hf-mem`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`1,932` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `hf-mem` (`huggingface/skills`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `SKILL.md`

### Preflight & Security Disposition
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Content Review**: Concise instruction-only skill documenting how to invoke `uvx hf-mem <model> -o json` to estimate GPU VRAM (weights, KV cache, engine overhead) and multi-GPU fit for Safetensors, GGUF, and ONNX models without downloading weights. No prompt injection, obfuscated commands, or undisclosed exfiltration.

### Required Permissions & Caveats
- **Permissions / Env**: Requires `uv` (`uvx`) and network access to PyPI and Hugging Face Hub; optional `HF_TOKEN` (or `--hf-token`) only when inspecting gated or private Hub repositories.
- **Caveats**: `SKILL.md` invokes `uvx hf-mem` without a pinned package version (fetching the latest `hf-mem` from PyPI on first run). Also note that `SKILL.md` frontmatter declares `license: mit` while the parent `huggingface/skills` repository metadata reports `Apache-2.0`.
