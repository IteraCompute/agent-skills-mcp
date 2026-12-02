# Security & Quality Audit — YouTube Transcript MCP Server

- **Upstream**: `kimtaeyoon83/mcp-server-youtube-transcript` (`.`)
- **Pinned Commit**: `bd3437acd016a50e07dea20a0abe68f59c39c3b7`
- **License**: `MIT`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `14` (`159,738` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit: `mcp-server-youtube-transcript`

- **Verdict**: `PASS`
- **Pinned Commit**: `bd3437acd016a50e07dea20a0abe68f59c39c3b7`
- **Package Version**: `@kimtaeyoon83/mcp-server-youtube-transcript@0.1.1`

### Inspected Files
- `package.json`, `smithery.yaml`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/youtube-fetcher.ts`, `src/apify-fallback.ts`, `src/twelvelabs-analyzer.ts`

### Preflight Findings Disposition
- **High (`npm-lifecycle-hook`)** in `package.json:1`: Defines `"prepare": "npm run build"`, a standard TypeScript compilation hook on repo prepare—not a `preinstall`/`postinstall` payload.

### Permissions, Environment Variables & Caveats
- **Env Vars**: None required for `get_transcript`. Optional `TWELVELABS_API_KEY` enables `analyze_video` (sends direct media URLs to TwelveLabs API); optional `APIFY_TOKEN` enables fallback via Apify Actor `johnvc/YoutubeTranscripts` when YouTube blocks direct requests.
- **Caveats**: Direct transcript fetching queries YouTube's internal `youtubei/v1/get_transcript` endpoint with an Android client profile, which may require updates if YouTube changes its internal API.
