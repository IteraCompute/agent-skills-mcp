# Security & Quality Audit — Anthropic Brand Guidelines

- **Upstream**: `anthropics/skills` (`skills/brand-guidelines`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`13,854` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security & Quality Audit — brand-guidelines

- **Upstream**: `anthropics/skills` (`skills/brand-guidelines`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Verdict**: `PASS`

## Inspected Files
- `SKILL.md` (73 lines)
- `LICENSE.txt` (referenced Apache-2.0)

## Preflight & Security Disposition
- **Preflight**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`.
- **Content Inspection**: Pure documentation skill specifying Anthropic's official hex color palette (`#141413`, `#faf9f5`, `#b0aea5`, `#e8e6dc`, `#d97757`, `#6a9bcc`, `#788c5d`), Poppins/Lora typography rules with Arial/Georgia fallbacks, and `python-pptx` RGB usage notes. Contains no executable scripts, network requests, credential references, or hidden instructions.

## Required Permissions & Caveats
- No environment variables, scripts, or network access required.
- Pre-installing Poppins and Lora fonts on the host improves rendering fidelity; otherwise falls back to Arial and Georgia.
