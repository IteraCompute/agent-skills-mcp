# Security & Quality Audit — Canvas Design

- **Upstream**: `anthropics/skills` (`skills/canvas-design`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `83` (`5,556,845` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security & Quality Audit — canvas-design

- **Upstream**: `anthropics/skills` (`skills/canvas-design`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0` (bundled fonts under SIL Open Font License in `canvas-fonts/*-OFL.txt`)
- **Verdict**: `PASS`

## Inspected Files
- `SKILL.md` (130 lines)
- Verified manifest of 81 font and OFL license files under `canvas-fonts/`

## Preflight & Security Disposition
- **Preflight**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`.
- **Content Inspection**: `SKILL.md` guides two-stage creation of a visual design philosophy `.md` document followed by a `.png` or `.pdf` artwork using bundled fonts in `./canvas-fonts`. Contains no executable scripts, shell hooks, external URLs, credential access, or instruction overrides.

## Required Permissions & Caveats
- No environment variables or network access required; bundled `.ttf` fonts include accompanying `*-OFL.txt` license notices.
- `SKILL.md` notes optionally downloading additional fonts if needed by the user, with no automated download commands or URLs.
