# Security & Quality Audit — Hugging Face Vision Trainer

- **Upstream**: `huggingface/skills` (`skills/huggingface-vision-trainer`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `12` (`206,890` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`huggingface/skills`, `skills/huggingface-vision-trainer`, `Apache-2.0`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `scripts/dataset_inspector.py`, `scripts/estimate_cost.py`, `scripts/image_classification_training.py`, `scripts/object_detection_training.py`, `scripts/sam_segmentation_training.py`
- **Preflight Findings Disposition**: 0 findings reported. Scripts use PEP 723 inline dependencies, query only `datasets-server.huggingface.co` (read-only dataset inspection) or load Hub datasets/models via standard `datasets`/`transformers` APIs with `trust_remote_code=False` by default.
- **Permissions / Env Vars**: `HF_TOKEN` (with write scope) required in HF Jobs secrets when `push_to_hub=True`; optional `hfjob` env fallback. Network access to Hugging Face Hub and Datasets Server.
- **Caveats**: Running cloud GPU training via HF Jobs requires a paid Hugging Face plan (Pro/Team/Enterprise) and incurs compute charges; passing `--trust_remote_code True` should only be done for trusted Hub repositories.
