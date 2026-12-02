# Security & Quality Audit — Hugging Face Gradio

- **Upstream**: `huggingface/skills` (`skills/huggingface-gradio`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`47,078` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`, plus verified manifest of `references/api-signatures.md`, `references/event-listeners.md`, `references/examples.md` (all Markdown).
- **Preflight Disposition**: `0` findings (`critical=0, high=0, medium=0, info=0`). No scripts, hooks, or external credential access.
- **Required Permissions & Env Vars**: None required by the skill itself; Python `gradio` (and `gradio[mcp]` when enabling `mcp_server=True`) is used when building user apps.
- **Caveats**: Pure reference skill for building Gradio `Interface`, `Blocks`, `ChatInterface`, `Workflow`, custom `gr.HTML`, `gr.Server`, and MCP-enabled apps.
