# Security & Quality Audit — Zhang Xuefeng Perspective

- **Upstream**: `alchaincyf/zhangxuefeng-skill` (`.`)
- **Pinned Commit**: `38bbd944e2ecbd7ec0232a7448fcb27ab4710da0`
- **License**: `MIT`
- **Category**: `career-education-advising`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `14` (`5,692,168` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

- **Pinned Commit**: `38bbd944e2ecbd7ec0232a7448fcb27ab4710da0`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `README.md`, `examples/demo-conversation.md`, `references/about-author.md`, `references/research/01-writings.md` through `06-timeline.md`
- **Preflight Findings**: 1 medium (`large-non-text-asset` on `assets/hero.gif`, 5,521,491 bytes). Inspected references confirm `assets/hero.gif` is a README header animation and `wechat-qrcode.jpg` is an author social QR image; neither contains executable payloads.
- **Security & Policy Review**: No prompt injection, secret exfiltration, or unpinned code execution. `SKILL.md` includes a version-check section instructing agents to read `.last-update-check` and optionally run `git -C <dir> ls-remote --tags` against `origin` every 30 days, explicitly prohibiting automatic updates without user approval.
- **Permissions / Env Vars**: None required; recommends WebSearch for live employment/admission statistics.
- **Caveats**: Persona roleplay distilled from Zhang Xuefeng's public statements prior to March 2026; users should verify current labor-market data and keep roleplay disclaimers in mind.
