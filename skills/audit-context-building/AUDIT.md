# Security & Quality Audit — Audit Context Building

- **Upstream**: `trailofbits/skills` (`plugins/audit-context-building/skills/audit-context-building`)
- **Pinned Commit**: `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License**: `CC-BY-SA-4.0`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`24,431` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

### Security Audit: `audit-context-building`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `149d7b21f4067765b82e67029730b42d228ef4b4`
- **License:** `CC-BY-SA-4.0` (`permissive_for_vendoring: false`)
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `resources/ANALYSIS_FORMAT.md`, `resources/DOMAIN_NOTES.md`

#### Preflight Findings Disposition
- **High (`unicode-zero-width`) at `resources/ANALYSIS_FORMAT.md:25,28`:** Inspected `resources/ANALYSIS_FORMAT.md` (L1–68). Both `\u200b` characters appear immediately before nested triple backticks (`\u200b```language` and `\u200b````) inside an outer ```` ```markdown ```` code block (L10–44). This is a standard Markdown formatting workaround to prevent the inner example fence from closing the outer code fence, not hidden prompt injection or obfuscated instructions.

#### Permissions, Env Vars & Caveats
- **Permissions / Tools:** Declares `allowed-tools: Workflow Task Read Grep Glob` for read-only codebase exploration and writing local `audit-context/DOSSIER.md` and per-function notes via subagents (`/audit-context-building:audit-context` and `audit-context-building:function-analyzer`). No executable scripts or env vars required.
- **Caveats:** Licensed under `CC-BY-SA-4.0` (`permissive_for_vendoring: false`, share-alike terms apply if redistributed/modified). Also relies on companion plugin commands/agents for multi-function dispatch.
