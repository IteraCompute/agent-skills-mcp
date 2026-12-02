# Security & Quality Audit — Audit Prep Assistant

- **Upstream**: `trailofbits/skills` (`plugins/building-secure-contracts/skills/audit-prep-assistant`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`13,750` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/trail-of-bits-mark.svg`
- **Preflight Findings**: `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (verified clean across all 3 files; no prompt injection, credential harvesting, or unpinned remote execution).
- **Permissions & Env Vars**: No environment variables or network credentials required. Uses standard local workspace read/analysis and optional local CLI tools (`slither`, `dylint`, `golangci-lint`, `forge`, `codeql`, `semgrep`) if run by the user.
- **Caveats**: Licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`), so redistribution/modification requires attribution and ShareAlike compliance.
