# Security & Quality Audit — Google Maps MCP Server

- **Upstream**: `cablate/mcp-google-map` (`.`)
- **Pinned Commit**: `47248eadd98c70daea4a2cbbe6493ecc41ebe2c8`
- **License**: `MIT`
- **Category**: `maps-geospatial`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `99` (`4,019,806` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 4`

## AI Security & Quality Review

## Security & Quality Audit — `mcp-google-map`

- **Pinned Commit**: `47248eadd98c70daea4a2cbbe6493ecc41ebe2c8`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `src/index.ts`, `src/cli.ts`, `src/core/BaseMcpServer.ts`, `src/utils/apiKeyManager.ts`, `src/services/PlacesSearcher.ts`, `README.md`

### Preflight Findings Disposition
- **High (`sensitive-credential-path`) at `.dockerignore:7-8`**: Lists `.npmrc` and `**/.npmrc` to exclude npm credentials from Docker build contexts.
- **Medium (`shell-exec-call`) at `tests/smoke.test.ts:117,120,754,879`**: Uses `spawn`/`execFileSync` solely within smoke tests.

### Functionality & Permissions
- Genuine MCP server (`@cablate/mcp-google-map@0.0.69`) exposing 18 read-only Google Maps tools (geocoding, places search/details, directions, distance matrix, elevation, timezone, weather, air quality, static maps, local SEO rank tracking) over `stdio`, Streamable HTTP, and standalone `exec` CLI.
- **Required Env Vars**: `GOOGLE_MAPS_API_KEY` (or `X-Google-Maps-API-Key` header in HTTP mode). Optional: `GOOGLE_MAPS_ENABLED_TOOLS`.
- **Caveats**: Requires Node.js `>=22` and a billing-enabled Google Cloud project with Places API (New), Routes API, and Geocoding API enabled; live API calls may incur charges.
