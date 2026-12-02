# Security & Quality Audit — BrowserAct

- **Upstream**: `browser-act/skills` (`browser-act`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`3,755` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md` (3,755 bytes)
- **Preflight Findings**: None (0 critical/high/medium/info).
- **Permissions / Env Vars**: Requires Python 3.12+ and `uv`, network access for PyPI installation (`uv tool install browser-act-cli --python 3.12`), local filesystem read/write for isolated browser profiles and session logs, and optional CDP access for `chrome-direct`.
- **Caveats**: `SKILL.md` is a discovery stub that instructs the agent to run `browser-act get-skills core --skill-version 2.0.2` to load full workflow instructions after installing `browser-act-cli` (PyPI package version is not pinned in the install command). Explicitly requires user confirmation before first-time install, browser creation, login, form submission, and file uploads, and discloses that `solve-captcha` sends only the challenge image externally while keeping cookies/sessions local.
