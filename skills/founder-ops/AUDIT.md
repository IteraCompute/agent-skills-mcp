# Security & Quality Audit — Founder Ops

- **Upstream**: `Jakeschincariol/founder-skill` (`skills/founder-ops`)
- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **License**: `MIT`
- **Category**: `business-strategy-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`3,105` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `founder-ops`

- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md` (70 lines, 3,105 bytes)
- **Preflight Findings**: None (`0 critical, 0 high, 0 medium, 0 info`).
- **Security Review**: Pure Markdown prompt instructions defining a 7-step day-one operations plan (daily cycle, supplier sourcing, staffing rota, SOPs, minimal software stack, local permits/insurance checklist, and risk register). Contains no executable scripts, no prompt-injection or concealment directives, no credential/secret access, and no unpinned remote execution. Explicitly includes a "Not legal advice" disclaimer advising verification with authorities/professionals.
- **Required Permissions & Env Vars**: No environment variables or API keys required. Reads `founder/idea.md`, `founder/offer.md`, and `founder/numbers.json`; writes `founder/ops.md` and updates `founder/numbers.json` in the local project directory; optionally uses public web lookup for supplier pricing and permit portals.
- **Caveats**: Designed as part of the `founder-skill` suite and expects upstream `founder/*` artifacts (or falls back to user inputs) and references `/founder-launch`.
