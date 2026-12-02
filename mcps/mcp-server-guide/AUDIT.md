# Security & Quality Audit — Figma MCP Server Guide

- **Upstream**: `figma/mcp-server-guide` (`.`)
- **Pinned Commit**: `b87e166152958ad0cac17c709db63c7cf0e40e56`
- **License**: `NOASSERTION`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `242` (`3,661,796` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Pinned Commit**: `b87e166152958ad0cac17c709db63c7cf0e40e56`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `server.json`, `.mcp.json`, `mcp.json`, `plugin.json`, `.antigravity-plugin/mcp_config.json`, `.claude-plugin/plugin.json`, `gemini-extension.json`, `README.md`, `skills/figma-use/SKILL.md`, `skills/figma-use/references/plugin-api-standalone.d.ts`, `workflow-skills/video-interaction-mapper/scripts/extract_key_frames.py`.

### Preflight Findings Disposition
- **4x High (`unicode-zero-width`)** in `skills/figma-use/references/plugin-api-standalone.d.ts` (lines 7454, 7464) and `skills-figquery/figma-use/references/plugin-api-standalone.d.ts` (lines 7454, 7464): Verified to be benign U+200D zero-width joiner characters inside the `"👨‍👧"` emoji example in Figma Plugin API JSDoc explaining UTF-16 surrogate pairs. No hidden instructions or code execution found.

### Permissions, Env Vars & Caveats
- **Runtime Model**: This repository is the official Figma MCP Server (`com.figma.mcp/mcp`, v`2.2.246`) configuration, documentation, and companion skills bundle pointing to Figma's hosted Streamable HTTP endpoint (`https://mcp.figma.com/mcp`). There is no local MCP server process; clients connect over HTTPS with Figma OAuth.
- **Caveats**: Requires a Figma account and OAuth consent in the MCP client; Starter/View/Collab seats are rate-limited to 6 read tool calls/month, and Dev/Full seats follow Tier 1 REST API limits. Optional companion scripts in `workflow-skills/video-interaction-mapper/scripts/` invoke `ffmpeg`/`ffprobe` locally only when users run those standalone skill workflows.
