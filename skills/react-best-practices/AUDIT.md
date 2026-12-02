# Security & Quality Audit — Vercel React Best Practices

- **Upstream**: `vercel-labs/agent-skills` (`skills/react-best-practices`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `76` (`238,479` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`, `skills/react-best-practices`)
- **Inspected Files**: `SKILL.md`, `README.md`, `metadata.json`, `AGENTS.md` (header/TOC and keyword-matched sections), and keyword scan across all 76 files (`rules/*.md`).
- **Preflight Disposition**: 0 findings (`critical: 0, high: 0, medium: 0, info: 0`).
- **Security Review**: Pure Markdown/JSON documentation containing 70 React and Next.js performance rules. Keyword matches for `cookies`/`document.cookie` are benign educational SSR/client caching examples (`server-after-nonblocking.md`, `js-cache-storage.md`, `js-cache-function-results.md`, `rendering-hydration-no-flicker.md`). Zero executable scripts or prompt injection.
- **Required Permissions / Env**: Read-only documentation context; no runtime permissions or environment variables needed.
- **Caveats**: Repository-level `license_spdx` is `NOASSERTION` (`permissive_for_vendoring: false`) due to missing root `LICENSE` file, though `SKILL.md` frontmatter specifies `license: MIT`. Confirm vendoring rights before redistribution.
