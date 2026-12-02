# Security & Quality Audit — PM Skill Creator

- **Upstream**: `deanpeters/Product-Manager-Skills` (`plugins/pm-define/skills/pm-skill-creator`)
- **Pinned Commit**: `476ae12917b8e77609eb956bcc2203a4e4ec857d`
- **License**: `NOASSERTION`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`18,424` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `476ae12917b8e77609eb956bcc2203a4e4ec857d`
- **Inspected Files:** `SKILL.md` (plus upstream `README.md` and `LICENSE`).
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info. Contains only conversational skill-authoring instructions and examples; no executable scripts or prompt injection patterns are present.
- **Permissions / Env Vars:** None required.
- **Caveats:** `permissive_for_vendoring` is `false` under the upstream **CC BY-NC-SA 4.0** non-commercial share-alike license. References sibling skills (`workshop-facilitation`, `skill-authoring-workflow`) and parent-repo validation scripts (`scripts/check-skill-metadata.py`, `scripts/check-skill-triggers.py`, `scripts/test-a-skill.sh`) that are not bundled inside this skill directory.
