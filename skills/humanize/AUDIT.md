# Security & Quality Audit — Humanize Entry Command (/humanize)

- **Upstream**: `epoko77-ai/im-not-ai` (`skills/humanize`)
- **Pinned Commit**: `e9793d75a584169108906ee5f7332b27898efef4`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`1,785` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate:** `humanize` (`epoko77-ai/im-not-ai` — `skills/humanize`)
- **Pinned Commit:** `e9793d75a584169108906ee5f7332b27898efef4`
- **Verdict:** `PASS_WITH_NOTES`
- **License:** MIT (`permissive_for_vendoring: true`)

### Inspected Files
- `SKILL.md`

### Preflight & Security Disposition
- Preflight reported 0 critical/high/medium/info findings.
- Single Markdown command wrapper (`disable-model-invocation: true`) that passes `$ARGUMENTS` and options (`--strict`, genre, strength, min severity) to the `humanize-korean` skill. No scripts, secrets, or unsafe instructions present.

### Permissions & Caveats
- **Required Permissions / Env Vars:** None beyond file read access if the user passes a `.txt`/`.md` path.
- **Caveats:** Wrapper entrypoint only—requires the sibling `humanize-korean` skill (and optionally `/humanize-redo` for follow-up passes) to be installed alongside it.
