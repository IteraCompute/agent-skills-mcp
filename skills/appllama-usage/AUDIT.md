# Security & Quality Audit — Appllama Usage

- **Upstream**: `Appllama/appllama-skills` (`skills/appllama-usage`)
- **Pinned Commit**: `7682d2c38224e35366029dfac57e22d64d17f9f8`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`19,816` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `7682d2c38224e35366029dfac57e22d64d17f9f8`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`, `references/build-from-scratch.md`, `references/improve-a-screen.md`, `references/research-methods.md`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (clean).
- **Required Permissions & Dependencies:** Declares an external MCP dependency (`appllama`) over `streamable_http` at `https://mcp.appllama.io/mcp` in `agents/openai.yaml`. Requires an active Appllama account/credits (1,500 monthly Pro credits; `get_credits` is free) and local workspace write access when saving reference boards under `research/<category>/`.
- **Security & Caveats:** No prompt injection, credential harvesting, or executable scripts. Explicitly prohibits dataset harvesting and watermark reproduction. References companion skill `appllama-app-design-skill` and local iOS/Android simulators for full build verification.
