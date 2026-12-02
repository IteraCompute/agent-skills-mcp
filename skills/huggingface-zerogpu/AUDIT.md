# Security & Quality Audit — Hugging Face ZeroGPU

- **Upstream**: `huggingface/skills` (`skills/huggingface-zerogpu`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`34,909` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`huggingface/skills`, `skills/huggingface-zerogpu`, `Apache-2.0`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `references/concurrency.md`, `references/cuda-and-deps.md` (5 markdown files total, no executable scripts)
- **Preflight Findings Disposition**: 0 findings reported. Documentation includes standard PyPI JSON inspection examples (`curl -s https://pypi.org/pypi/.../json | python3 -c ...`) and no unsafe `curl | sh`, obfuscated loaders, or prompt injection.
- **Permissions / Env Vars**: References `SPACES_ZERO_GPU`, `GRADIO_CACHE_EXAMPLES`, and `GRADIO_CACHE_MODE` runtime environment variables used by Hugging Face Spaces.
- **Caveats**: Applicable specifically to Gradio SDK Spaces running on ZeroGPU hardware; excludes Docker and Static Spaces.
