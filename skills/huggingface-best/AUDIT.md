# Security & Quality Audit — Hugging Face Best Model Finder

- **Upstream**: `huggingface/skills` (`skills/huggingface-best`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`5,986` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`
- **Preflight Disposition**: `0` findings (`critical=0, high=0, medium=0, info=0`). No executable scripts or hidden instructions present.
- **Required Permissions & Env Vars**: Optional Hugging Face token via `~/.cache/huggingface/token` (or `hf` CLI session) for authenticated `huggingface.co/api/...` requests.
- **Caveats**: Examples invoke `curl` and `jq` against `https://huggingface.co/api/...` and `hf models info`; relies on local token file only when querying official HF endpoints.
