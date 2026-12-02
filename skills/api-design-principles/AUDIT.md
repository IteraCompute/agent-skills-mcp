# Security & Quality Audit — API Design Principles

- **Upstream**: `wshobson/agents` (`plugins/backend-development/skills/api-design-principles`)
- **Pinned Commit**: `c96b5f6552dba32e4492307493ee613581430715`
- **License**: `MIT`
- **Category**: `backend-api-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`41,488` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `c96b5f6552dba32e4492307493ee613581430715` (`wshobson/agents`, MIT)
- **Inspected Files**: `SKILL.md`, `assets/api-design-checklist.md`, `assets/rest-api-template.py`, `references/details.md`, `references/graphql-schema-design.md`, `references/rest-best-practices.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Assessment**: Educational REST and GraphQL design references, checklist, and sample FastAPI/Ariadne snippets. No prompt injection, hidden instructions, credential harvesting, or external network beacons.
- **Permissions / Env Vars**: None required.
- **Caveats**: `assets/rest-api-template.py` uses permissive `allowed_hosts=["*"]` and `allow_origins=["*"]` (with `allow_credentials=False` and `TODO` comments to restrict in production), and `references/rest-best-practices.md` shows an in-memory `RateLimiter` dict for illustration only.
