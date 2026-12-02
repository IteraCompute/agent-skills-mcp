# Security & Quality Audit — Write

- **Upstream**: `tw93/Waza` (`plugins/waza/skills/write`)
- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `14` (`143,409` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `write` (`tw93/Waza`)

- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `scripts/check-punctuation.sh`, `scripts/check_punctuation.py` (plus 11 `references/` markdown files; 14 files, 143,409 bytes)
- **Preflight Findings**: `critical: 0, high: 0, medium: 0, info: 0` (clean)
- **Permissions & Environment Variables**: None required. `check_punctuation.py` uses Python stdlib only (`argparse`, `re`, `sys`) and performs local read-only text scanning or stdout `--fix` formatting.
- **Assessment & Caveats**: Rewrites and polishes Chinese/English prose, technical docs, release notes, social copy, and i18n product localization while preserving author voice and removing AI-style patterns (such as em-dashes). Includes a privacy scan checklist for document review and explicitly withholds publish/commit authority unless authorized. No network calls, credential access, or unsafe execution patterns.
