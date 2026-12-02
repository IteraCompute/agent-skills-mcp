# Security & Quality Audit — Superpowers Writing Skills

- **Upstream**: `obra/superpowers` (`skills/writing-skills`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `10` (`109,380` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

# Security & Quality Audit — writing-skills

- **Upstream**: `obra/superpowers` (`skills/writing-skills`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT`
- **Verdict**: `PASS`

## Inspected Files
- `SKILL.md` (399 lines)
- `render-graphs.js` (169 lines)
- `references/CLAUDE_MD_TESTING.md`, `references/anthropic-best-practices.md`, `references/bulletproofing.md`, `references/discovery.md`, `references/flowcharts.md`, `references/graphviz-conventions.dot`, `references/persuasion-principles.md`, `references/testing-skills-with-subagents.md`

## Preflight & Security Disposition
- **Preflight**: `critical: 0`, `high: 0`, `medium: 1`, `info: 0`.
- **Medium finding (`render-graphs.js:18`)**: `import { execFileSync } from 'child_process'` is used solely to invoke `execFileSync('dot', ['-V'])` and `execFileSync('dot', ['-Tsvg'], { input: dotContent })` with fixed arguments and no shell interpolation. Extracts `dot` code blocks from local `SKILL.md` files and writes `.svg`/`.dot` outputs into `<skillDir>/diagrams/`.
- **Prompt Safety**: No prompt injection, hidden instructions, credential access, or outbound network calls.

## Required Permissions & Caveats
- No environment variables or network access required.
- Optional Node.js runtime and system Graphviz (`dot`) binary are needed only when running `render-graphs.js` manually.
