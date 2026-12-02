# Security & Quality Audit — Hugging Face LoRA Space Builder

- **Upstream**: `huggingface/skills` (`skills/huggingface-lora-space-builder`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`120,138` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`, `references/zerogpu-and-publishing.md`, and verified manifest of all 8 Markdown files under `references/`.
- **Preflight Disposition**: `0` findings (`critical=0, high=0, medium=0, info=0`). No executable scripts present.
- **Required Permissions & Env Vars**: Uses existing `huggingface_hub.get_token()` / `HF_TOKEN` when available, or requests a write-scoped HF token only when needed to read private/gated LoRAs and publish a Space; stores `HF_TOKEN` as a Space secret (`add_space_secret`) if the runtime needs private/gated access.
- **Caveats**: Requires user confirmation of target username and batched approval of `app.py`, `requirements.txt`, and `README.md` before publishing (`private=True` by default). Note that recent base models may reference `git+https://github.com/huggingface/diffusers` in generated Space `requirements.txt`. ZeroGPU requires PRO/Team/Enterprise accounts (otherwise falls back to CPU).
