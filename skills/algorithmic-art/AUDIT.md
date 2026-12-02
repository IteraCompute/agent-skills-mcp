# Security & Quality Audit — Algorithmic Art (p5.js)

- **Upstream**: `anthropics/skills` (`skills/algorithmic-art`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`61,209` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security & Quality Audit — algorithmic-art

- **Upstream**: `anthropics/skills` (`skills/algorithmic-art`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Verdict**: `PASS`

## Inspected Files
- `SKILL.md` (405 lines)
- `templates/generator_template.js` (223 lines)
- `templates/viewer.html` (599 lines)

## Preflight & Security Disposition
- **Preflight**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`.
- **Code & Template Inspection**: `generator_template.js` provides deterministic seeded p5.js boilerplate (`randomSeed`, `noiseSeed`, `saveCanvas`). `viewer.html` provides a self-contained HTML artifact scaffold with seed navigation and parameter sliders, loading `p5.min.js` v1.7.0 from `cdnjs.cloudflare.com` and `Poppins`/`Lora` fonts from `fonts.googleapis.com`. No `eval`, telemetry beacons, credential access, or prompt injection found.

## Required Permissions & Caveats
- No environment variables, backend servers, or filesystem permissions required at runtime.
- Generated HTML artifacts require browser network access to `cdnjs.cloudflare.com` and `fonts.googleapis.com` unless bundled offline.
