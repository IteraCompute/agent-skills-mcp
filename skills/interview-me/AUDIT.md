# Security & Quality Audit — Interview Me

- **Upstream**: `addyosmani/agent-skills` (`skills/interview-me`)
- **Pinned Commit**: `57d90c8b288b6d87787e6451f24af6e095ef4488`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2025 Addy Osmani)
- **Category**: `architecture-planning`
- **Audit Date**: `2026-12-05`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `1` upstream file (`SKILL.md`, 15,080 bytes) + copied `LICENSE` (`2` total)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## Line-by-Line Inspection Notes

Inspected `SKILL.md` (lines 1–235) and `LICENSE` (lines 1–21) in full:

1. **Prompt & Instruction Safety**: `SKILL.md` provides a structured, interactive requirements-discovery interview workflow (initial hypothesis + confidence percentage, one-question-at-a-time with attached guess, "want vs. should want" probe, 6-line statement of intent including explicit out-of-scope, explicit confirmation gate, and terminal stop rule). It explicitly forbids running in non-interactive CI/scheduled loops (`Loading Constraints`, line 36). Contains no prompt-injection overrides, concealed actions, or hidden Unicode characters.
2. **File & Execution Scope**: Pure Markdown prompt instructions; bundles zero scripts, zero binaries, and makes zero filesystem or network calls by itself. Downstream file saving (`docs/intent/[topic].md`) is strictly opt-in after explicit user confirmation.
3. **License Compliance**: Permissive `MIT` license verified in repository root `LICENSE` and vendored alongside `SKILL.md`.

## Required Capabilities

- Conversational interactive session with a live user; no external tools, binaries, environment variables, or network access required.
