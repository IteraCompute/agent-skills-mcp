# Security & Quality Audit — Replica Recon

- **Upstream**: `Jakeschincariol/replica-skill` (`replica-recon`)
- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **License**: `MIT`
- **Category**: `architecture-planning`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`8,122` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `77c9436fb3d18c3d58169efb8caf4fe906b0dc51`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `features.csv`, `recon-map.md`
- **Preflight Findings**: None (0 critical, 0 high, 0 medium, 0 info).
- **Security & Policy Review**: Prompt instructions strictly enforce clean-room reconnaissance using only public documentation, app store listings, or the user's own account. Explicitly forbids automated scraping, credential harvesting, binary decompilation, private API extraction, or bypassing login/paywall controls.
- **Permissions / Env Vars**: None required; optional user-operated browser session for inspecting public or user-owned views.
- **Caveats**: Output files (`replica/recon.md`, `replica/features.csv`, `replica/screens/`) are written locally into the user's workspace; reference screenshots are explicitly marked never to be shipped.
