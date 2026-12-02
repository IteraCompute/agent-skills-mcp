# Security & Quality Audit — Social Listening Brief

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/social-listening-brief`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`2,671` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`  
**Inspected Files:** `skills/social-listening-brief/SKILL.md`, repository `README.md`  
**Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).  

**Security & Quality Assessment:**  
- **Content & Safety:** Pure Markdown workflow (`SKILL.md`, 2,671 bytes) with no bundled scripts. No prompt injection, hidden instructions, or unauthorized external beacons.  
- **Permissions & Env Vars:** Declares `allowed-tools: Bash, Read, Write, WebFetch` and `SCRAPECREATORS_API_KEY` in `metadata.openclaw.requires.env` for querying public social feeds via ScrapeCreators.  
- **Caveats:** Requires `SCRAPECREATORS_API_KEY` and relies on public social data only; appropriately instructs the agent to caveat non-exhaustive coverage and cross-community sentiment differences.
