# Security & Quality Audit — Skill Creator & Eval Optimizer

- **Upstream**: `anthropics/skills` (`skills/skill-creator`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `prompt-engineering-evals`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `18` (`230,646` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Audit Verdict:** `PASS`  
**Pinned Commit:** `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/skill-creator`, Apache-2.0)  
**Preflight Disposition:** `0` critical, `0` high, `0` medium, `0` info findings.  

**Inspected Files:** `SKILL.md`, `agents/grader.md`, `agents/comparator.md`, `agents/analyzer.md`, `eval-viewer/generate_review.py`, `scripts/run_eval.py`, `scripts/run_loop.py`, `scripts/improve_description.py`, `scripts/aggregate_benchmark.py`, `scripts/generate_report.py`, `scripts/package_skill.py`, and `scripts/quick_validate.py`.  

**Security & Quality Assessment:**  
- No prompt injection, hidden instructions, or unauthorized exfiltration found. All grading, comparison, and benchmarking workflows are transparent and documented.  
- `eval-viewer/generate_review.py` binds its stdlib HTTP server strictly to `127.0.0.1` (no external exposure) and embeds workspace outputs locally.  

**Permissions & Caveats:**  
- Requires filesystem read/write access (writes temporary `.claude/commands/<name>-skill-<id>.md` files during `run_eval.py` and cleans them in `finally`), subprocess execution for `claude -p` (relying on existing local Claude Code session auth; unsets `CLAUDECODE` env var for nested CLI calls), and optional local browser launch (`webbrowser.open`) or `lsof` port cleanup.  
- No hardcoded secrets or extra API keys required in skill configuration.
