# Security & Quality Audit — Hugging Face Datasets

- **Upstream**: `huggingface/skills` (`skills/huggingface-datasets`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`4,671` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`
- **Preflight Disposition**: `0` findings (`critical=0, high=0, medium=0, info=0`). Single Markdown file with no bundled scripts.
- **Required Permissions & Env Vars**: `HF_TOKEN` (optional for public datasets; required for gated/private datasets and `hf upload` / `@huggingface/hub` uploads).
- **Caveats**: Covers optional upload of local agent session traces (`~/.claude/projects`, `~/.codex/sessions`, `~/.pi/agent/sessions`) and explicitly advises defaulting to `--private` repos because traces may contain prompts, paths, secrets, or PII. CLI examples use unpinned `npx -y @huggingface/hub`.
