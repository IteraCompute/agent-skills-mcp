# Security & Quality Audit — Hugging Face Papers

- **Upstream**: `huggingface/skills` (`skills/huggingface-papers`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `academic-research-papers`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`9,586` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`
- **Preflight Disposition**: `0` findings (`critical=0, high=0, medium=0, info=0`). No scripts or external exfiltration patterns.
- **Required Permissions & Env Vars**: No authentication required for reading public paper Markdown (`hf.co/papers/{ID}.md`) or metadata (`/api/papers/{ID}`); `HF_TOKEN` is required only for authenticated endpoints (Daily Papers / search examples and write actions such as claiming authorship, indexing papers, or updating paper links).
- **Caveats**: Categorized under new fine-grained category `academic-research-papers` since the skill is dedicated to AI research paper lookup, Markdown extraction, and arXiv/HF Paper Pages metadata.
