# Security & Quality Audit — LinkedIn Repurposer

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-repurposer`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`7,834` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-repurposer`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-repurposer`, MIT)
- **Inspected Files:** `SKILL.md` and bundle-level `references/operating-rules.md`, `scripts/memory.py`, and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Single-file `SKILL.md` skill with no executable scripts; preserves source facts/numbers, strips cross-platform artifacts, moves links to first comment, and requires user approval before calling `lib.publish`.
- **Permissions & Env Vars:** Works offline/manual with zero keys. Optional `PUBLORA_API_KEY` + `LINKEDIN_PLATFORM_ID` when using the parent bundle's publishing helper.
- **Caveats:** References parent-bundle files (`../../references/voice-rules.md`, `../../references/operating-rules.md`, `../../references/precedence.md`, `../../references/hook-formulas.md`, `../../scripts/memory.py`, and `lib.publish`) located outside `skills/linkedin-repurposer/`.
