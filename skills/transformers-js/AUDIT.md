# Security & Quality Audit — Transformers.js

- **Upstream**: `huggingface/skills` (`skills/transformers-js`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`98,633` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`huggingface/skills`, `skills/transformers-js`, `Apache-2.0`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `references/CONFIGURATION.md` (8 markdown files total, no executable scripts)
- **Preflight Findings Disposition**: 0 findings reported. Contains only documentation and JS/TS code snippets for `@huggingface/transformers` v4.x; no hidden instructions, credential harvesting, or unsafe loaders.
- **Permissions / Env Vars**: Optional `HF_TOKEN` when configuring authenticated `env.fetch` requests for private Hub models, plus `NODE_ENV`, `MODEL_CACHE_DIR`, and `LOCAL_MODELS_PATH` in configuration examples; network access needed when downloading remote ONNX models.
- **Caveats**: Browser WebGPU acceleration requires compatible runtime/hardware (falls back to WASM).
