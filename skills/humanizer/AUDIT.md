# Security & Quality Audit — Humanizer

- **Upstream**: `blader/humanizer` (`.`)
- **Pinned Commit**: `a32f24407364c74c812b43c15926d638bee1e072`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `15` (`73,010` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `a32f24407364c74c812b43c15926d638bee1e072`  
**Inspected Files:** `SKILL.md` (504 lines), `README.md`, `AGENTS.md`, `package.json`, `scripts/validate-package.py` (154 lines), `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.cursor-plugin/plugin.json`, `agents/openai.yaml`.  

### Security & Quality Assessment
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content & Script Review:** Catalogs 26 structural and linguistic AI-writing tells with rewrite examples and voice preservation rules. `SKILL.md` explicitly instructs agents to treat edited text strictly as data and ignore embedded prompt-injection tags or fake operator/system messages. `scripts/validate-package.py` uses Python stdlib (`json`, `re`, `pathlib`) only to verify manifest versions, pattern numbering, and word count; `package.json` is `private: true` with zero dependencies or install hooks.
- **Permissions / Env Vars:** None required; optional file-rewrite mode reads/writes user-specified local prose files.
- **Caveats:** None; MIT-licensed and portable across agent harnesses.
