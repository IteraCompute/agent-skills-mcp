# Security & Quality Audit — Remotion SaaS

- **Upstream**: `remotion-dev/skills` (`skills/remotion-saas`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`8,918` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary — `remotion-saas`
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53` (`remotion-dev/skills`, `v4.0.548`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `framework.md`, `player.md`, `rendering.md`, plus repo `README.md` and `package.json`.
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info`. Pure architectural guidance Markdown for building apps with Remotion (`@remotion/player`, `@remotion/renderer`, `@remotion/lambda`, Vercel/Cloudflare/Node SSR). Explicitly instructs never to ask users to paste AWS secrets into chat.
- **Required Permissions / Env Vars**: None for reading the skill. Implementing AWS Lambda rendering requires user-configured `REMOTION_AWS_ACCESS_KEY_ID` and `REMOTION_AWS_SECRET_ACCESS_KEY` in `.env`, plus optional Remotion `licenseKey` in `renderMedia()`.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`, no root `LICENSE` file). References official external templates and Remotion commercial licensing requirements.
