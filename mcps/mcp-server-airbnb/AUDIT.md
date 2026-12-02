# Security & Quality Audit — Airbnb Search MCP Server

- **Upstream**: `openbnb-org/mcp-server-airbnb` (`.`)
- **Pinned Commit**: `d5a8f18f5978b0a33dea4b3ec130c389bad845cc`
- **License**: `MIT`
- **Category**: `travel-transportation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `16` (`115,289` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 2`

## AI Security & Quality Review

# Security Audit: `@openbnb/mcp-server-airbnb`

- **Pinned Commit:** `d5a8f18f5978b0a33dea4b3ec130c389bad845cc`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `manifest.json`, `smithery.yaml`, `Dockerfile`, `index.ts`, `util.ts`, `sync-version.js`, `test-extension.js`, `test-amenities.js`, `README.md`

## Preflight Findings Disposition
- **High (`npm-lifecycle-hook` in `package.json:1`):** `prepare: npm run build` runs `sync-version.js`, `tsc`, and `shx chmod +x dist/*.js`. Benign standard TypeScript build hook.
- **Medium (`shell-exec-call` in `test-amenities.js:2`, `test-extension.js:8`):** `spawn('node', ['dist/index.js', ...])` is strictly confined to local integration test scripts and is not executed by the MCP server runtime.

## Permissions, Network & Caveats
- Makes outbound HTTPS requests to `www.airbnb.com`, and optionally geocodes location strings via `photon.komoot.io` / `nominatim.openstreetmap.org` unless `DISABLE_GEOCODING=true`.
- Complies with Airbnb's `robots.txt` by default unless `IGNORE_ROBOTS_TXT=true` or `--ignore-robots-txt` is explicitly configured.
- No credential harvesting, prompt injection, or undisclosed external beacons detected.
