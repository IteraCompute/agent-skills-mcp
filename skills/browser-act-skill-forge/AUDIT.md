# Security & Quality Audit — BrowserAct Skill Forge

- **Upstream**: `browser-act/skills` (`browser-act-skill-forge`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `4` (`74,764` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `references/exploration_extraction.md`, `references/exploration_operation.md`, `references/output_template.md`
- **Preflight Findings**: None (0 critical/high/medium/info).
- **Permissions / Env Vars**: Requires `browser-act` skill/CLI and configured BrowserAct API key; reads/writes generated skill packages under `output/{skill-name}/` and temporary artifacts under `tmp/`.
- **Caveats**: Instructs agents to reverse-engineer site APIs/DOM via the user's browser session and generate reusable `SKILL.md` + `scripts/*.py` packages; forbids third-party scraping SaaS platforms and includes an offline-mode HAR protocol (`network offline on`) to test form submissions without side effects. Users remain responsible for respecting target website terms of service and authorization boundaries.
