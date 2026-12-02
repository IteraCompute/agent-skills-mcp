# Security & Quality Audit — Chaos Engineer

- **Upstream**: `Jeffallan/claude-skills` (`plugin/skills/chaos-engineer`)
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`63,658` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `chaos-engineer`

- **Verdict**: `PASS`
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **Inspected Files**: `SKILL.md`, `references/chaos-tools.md`, `references/experiment-design.md`, plus pattern scan across `references/game-days.md`, `references/infrastructure-chaos.md`, and `references/kubernetes-chaos.md` (6 files, 63,658 bytes, no executable scripts).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: None required by the skill itself. Reference examples illustrate Kubernetes (`kubectl`), AWS (`AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` via CI secrets), Gremlin (`<gremlin-api-key>` placeholder), and Slack webhooks (`SLACK_WEBHOOK` CI secret).
- **Caveats**: Enforces steady-state verification, blast-radius caps, and automated rollback triggers before fault injection. All code blocks are reference documentation.
