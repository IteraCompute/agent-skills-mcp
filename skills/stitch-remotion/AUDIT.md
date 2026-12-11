# Security & Quality Audit — Stitch to Remotion Walkthrough Videos

- **Upstream**: `google-labs-code/stitch-skills` (`plugins/stitch-build/skills/remotion`)
- **Pinned Commit**: `953d8f86cb1d19517afc93350e376b56778ee73e`
- **License**: `Apache-2.0`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-11`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Repo scanned: `110` files (`664,590` bytes)
- Findings in vendored skill: `critical: 0`, `high: 0`, `medium: 0` (repo-wide mediums are `spawnSync` calls in Vitest/Node unit tests across sibling skills)

## AI Line-by-Line Inspection

### Inspected Files
- `SKILL.md` (386 lines), `README.md` (105 lines), `LICENSE`
- `scripts/download-stitch-asset.sh` (108 lines)
- `resources/composition-checklist.md`, `resources/screen-slide-template.tsx`
- `examples/WalkthroughComposition.tsx`, `examples/screens.json`

### Findings & Controls
- **Network & Credentials (`scripts/download-stitch-asset.sh`)**: Strictly validates `https://` URLs, invokes `curl -f --proto '=https' --proto-redir '=https'`, and only attaches `X-Goog-Api-Key: $STITCH_API_KEY` (with `-L` omitted so redirects never leak credentials cross-host) when targeting `stitch.googleapis.com` or `staging-stitch.sandbox.googleapis.com`. Unwraps JSON payloads via `node -e` or `python3 -c` using `sys.argv[1]` / `process.argv[1]` safely without shell interpolation.
- **Prompt Hygiene (`SKILL.md`)**: Explicit, transparent workflow for retrieving Stitch screens via MCP tools and generating Remotion React/TypeScript compositions; zero hidden directives, zero credential harvesting, and explicit warning against unauthenticated `curl` on Stitch `downloadUrl` endpoints.
- **Templates & Examples**: Clean React/Remotion TSX components (`ScreenSlide.tsx`, `WalkthroughComposition.tsx`) and JSON manifest (`screens.json`) with no external network calls or obfuscated code.
