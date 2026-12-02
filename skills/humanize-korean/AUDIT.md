# Security & Quality Audit — Humanize Korean (Codex)

- **Upstream**: `epoko77-ai/im-not-ai` (`codex/skills/humanize-korean`)
- **Pinned Commit**: `e9793d75a584169108906ee5f7332b27898efef4`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`9,893` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate:** `humanize-korean` (`epoko77-ai/im-not-ai` — `codex/skills/humanize-korean`)
- **Pinned Commit:** `e9793d75a584169108906ee5f7332b27898efef4`
- **Verdict:** `PASS_WITH_NOTES`
- **License:** MIT (`permissive_for_vendoring: true`)

### Inspected Files
- `SKILL.md`
- `agents/openai.yaml`
- `references` (git symlink pointing to `../../../skills/humanize-korean/references`)
- `scripts/prepare_monolith_input.py`, `scripts/reassemble_chunks.py`, `scripts/verify_change_rate.py`, `scripts/verify_gates.py` (launcher stubs)
- Shared target scripts in repo `scripts/` and `skills/humanize-korean/references/metrics*.py`

### Preflight & Security Disposition
- Preflight reported 0 critical/high/medium/info findings.
- Python launcher stubs resolve `Path(__file__).resolve().parents[4] / "scripts"` and delegate to stdlib-only Korean NLP metrics, sanitization, chunking, and diff-rate verification scripts. No network calls, obfuscation, or secret access found.
- `SKILL.md` explicitly treats pasted user text as untrusted data (prompt-injection defense) and enforces 30%/50% change-rate gates.

### Permissions & Caveats
- **Required Permissions / Env Vars:** Local Python 3 execution and read/write access to `_workspace/` in the working directory. No API keys required.
- **Caveats:** Not standalone if vendored in isolation—`references` is a relative symlink (`../../../skills/humanize-korean/references`) and `scripts/*.py` launchers expect the full `epoko77-ai/im-not-ai` repository layout (on Windows without symlinks, `references` checks out as a 42-byte path file).
