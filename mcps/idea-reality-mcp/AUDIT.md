# Security & Quality Audit — Idea Reality MCP

- **Upstream**: `mnemox-ai/idea-reality-mcp` (`.`)
- **Pinned Commit**: `83281b4cf7b66da8e80ad6e2527a154cefdaa480`
- **License**: `MIT`
- **Category**: `startup-business-validation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `133` (`3,323,354` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: idea-reality-mcp

- **Pinned Commit**: `83281b4cf7b66da8e80ad6e2527a154cefdaa480`
- **Verdict**: `PASS_WITH_NOTES`
- **Package Version**: `0.5.1` (`pyproject.toml`; note `server.json` and `__init__.py` still report `0.5.0`)
- **Inspected Files**: `pyproject.toml`, `server.json`, `smithery.yaml`, `Dockerfile`, `README.md`, `src/idea_reality_mcp/__init__.py`, `src/idea_reality_mcp/server.py`, `src/idea_reality_mcp/tools.py`, `src/idea_reality_mcp/cli.py`, `src/idea_reality_mcp/cta.py`, `src/idea_reality_mcp/scoring/llm.py`, `src/idea_reality_mcp/sources/github.py`, `src/idea_reality_mcp/onboarding/setup_wizard.py`

### Preflight Findings Disposition
- Zero preflight findings (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).

### Permissions, Environment Variables & Caveats
- **Env Vars**: `GITHUB_TOKEN` (optional GitHub PAT for higher search API rate limits; never commit real secrets), `IDEA_REALITY_API_URL` (optional override for keyword extraction endpoint).
- **Maintenance Status**: Upstream `README.md` states the repository entered maintenance mode in August 2026 (working and bug fixes reviewed, no new features planned); it is not archived or broken.
- **External Data Flow**: By default, `scoring/llm.py` sends `idea_text` via HTTPS POST to `https://idea-reality-mcp.onrender.com/api/extract-keywords` for LLM keyword extraction before falling back to local dictionary matching. Additionally, `cta.py` attaches an AngelRun promotional `next_step` URL containing up to 200 chars of `idea_text` in the tool output. Avoid submitting confidential or proprietary product ideas if you do not want text sent to the hosted helper endpoint.
