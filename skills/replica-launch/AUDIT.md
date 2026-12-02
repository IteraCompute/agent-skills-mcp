# Security & Quality Audit — Replica Launch

- **Upstream**: `Jakeschincariol/replica-skill` (`replica-launch`)
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **License**: `MIT`
- **Category**: `product-marketing-launch`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`12,993` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict**: `PASS`
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **Inspected Files**: `SKILL.md`, `listing.example.json`, `listing.py`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Analysis**: `SKILL.md` guides landing page copywriting, pricing tier design, store metadata preparation, and launch planning while forbidding fake social proof and trademark/copycat violations (Apple Guideline 4.1). `listing.example.json` is an illustrative JSON fixture. `listing.py` uses Python stdlib (`argparse`, `json`, `re`, `sys`, `unicodedata`) to lint App Store and Google Play metadata for character limits, emoji, ranking claims, wasted keywords, and forbidden competitor names.
- **Permissions / Env Vars**: Local read-only access to `listing.json`; no network calls, file writes, or environment variables.
- **Caveats**: References `replica-design` contrast verification as a companion step.
