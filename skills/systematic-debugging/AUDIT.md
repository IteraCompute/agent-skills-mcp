# Security & Quality Audit — Superpowers Systematic Debugging

- **Upstream**: `obra/superpowers` (`skills/systematic-debugging`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2025 Jesse Vincent)
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `6` upstream files + copied `LICENSE` (`7` total)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## Line-by-Line Inspection Notes

All 6 upstream files were inspected in full (`SKILL.md`, `condition-based-waiting.md`, `condition-based-waiting-example.ts`, `defense-in-depth.md`, `root-cause-tracing.md`, `find-polluter.sh`):

1. **Prompt & Instruction Safety**: Clean engineering guidance enforcing root-cause analysis before proposing fixes. Zero prompt injection, zero concealed directives, zero Unicode smuggling.
2. **Script Audit (`find-polluter.sh`)**: Pure local Bash helper that discovers matching test files via `find .` and runs `npm test "$TEST_FILE"` one by one to identify which test creates an unwanted artifact. Makes no network requests, modifies no host settings, and reads no secrets.
3. **Reference Example (`condition-based-waiting-example.ts`)**: Documentation-only TypeScript polling helper demonstrating event-based test waiting; no external dependencies or side effects.

## Required Capabilities

- No network access or credentials required. Optional local Bash + `npm test` only if you run `find-polluter.sh`.
