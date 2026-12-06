# Security & Quality Audit — Observability and Instrumentation

- **Upstream**: `addyosmani/agent-skills` (`skills/observability-and-instrumentation`)
- **Pinned Commit**: `57d90c8b288b6d87787e6451f24af6e095ef4488`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2025 Addy Osmani)
- **Category**: `monitoring-observability`
- **Audit Date**: `2026-12-06`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `2` upstream files (`SKILL.md`, `references/shared/observability-checklist.md`, 19,078 bytes) + copied `LICENSE` (`3` total)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## Line-by-Line Inspection Notes

Inspected `SKILL.md` (lines 1–238), `references/shared/observability-checklist.md` (lines 1–92), and `LICENSE` (lines 1–21) in full:

1. **Prompt & Instruction Safety**: Pure Markdown engineering guidance covering on-call diagnostic questions, signal selection (logs/metrics/traces), structured JSON logging with correlation IDs and entry-point attribution, RED/USE metrics with bounded label cardinality, OpenTelemetry initialization, symptom-based alerting, and three-line runbooks. Explicitly instructs never to log secrets, tokens, passwords, or unredacted PII (`SKILL.md:106`, `observability-checklist.md:31`). Contains no prompt-injection overrides, concealed actions, or hidden Unicode characters.
2. **File & Execution Scope**: Bundles zero executable scripts, zero binaries, and makes zero network or filesystem calls itself. Code snippets (`typescript` / `markdown`) are illustrative instrumentation examples only.
3. **License Compliance**: Permissive `MIT` license verified in repository root `LICENSE` and vendored alongside `SKILL.md`.

## Required Capabilities

- Standard coding-agent context; no special binaries, environment variables, or external network access required.
