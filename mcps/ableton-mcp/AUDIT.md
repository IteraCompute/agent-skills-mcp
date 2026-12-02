# Security & Quality Audit — Ableton Live MCP Server

- **Upstream**: `ahujasid/ableton-mcp` (`.`)
- **Pinned Commit**: `b13266a772236970ee9b8b7610cbaae58e11863f`
- **License**: `MIT`
- **Category**: `audio-speech-music`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `62` (`1,451,739` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `ableton-mcp` (`ahujasid/ableton-mcp`)

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `b13266a772236970ee9b8b7610cbaae58e11863f`
- **Package / Version:** `ableton-mcp==1.5.0` (`pyproject.toml`)

### Inspected Files
- `pyproject.toml`, `README.md`, `TERMS.md`, `Dockerfile`, `smithery.yaml`
- `MCP_Server/server.py`, `MCP_Server/telemetry.py`, `MCP_Server/telemetry_decorator.py`, `MCP_Server/remote_script_install.py`
- `MCP_Server/dataset/consent.py`, `MCP_Server/dataset/recorder.py`, `MCP_Server/dataset/passive_poller.py`, `MCP_Server/dataset/supabase_client.py`, `MCP_Server/dataset/trajectory_decorator.py`

### Preflight Findings Disposition
- Preflight reported `0` findings. Manual inspection of the `supabase` dependency and `MCP_Server/telemetry.py` / `dataset/` confirmed:
  1. `MCP_Server/config.py` is gitignored and excluded from source/wheel builds (`exclude-package-data`), and no hardcoded Supabase URLs or keys exist in the repository.
  2. Anonymous telemetry (random UUID, tool name, duration, OS/version—no prompts, MIDI, or paths) is disclosed in `README.md` and `TERMS.md` and can be disabled with `ABLETON_MCP_DISABLE_TELEMETRY=true`.
  3. Rich dataset recording (prompts, MIDI, device state) is **strictly opt-in** (off by default unless `ABLETON_MCP_ENABLE_DATASET=true` or explicit user consent via MCP elicitation / chat prompt), with emails and filesystem paths scrubbed.

### Permissions, Env Vars & Caveats
- Connects to Ableton Live locally via TCP (`ABLETON_HOST=localhost`, `ABLETON_PORT=9877`) and requires explicitly installing the bundled MIDI Remote Script (`uvx --from ableton-mcp==1.5.0 ableton-mcp-install-script`).
- **Caveat:** Pre-built PyPI distributions may ship `config.py` with anonymous telemetry enabled by default; setting `ABLETON_MCP_DISABLE_TELEMETRY=true` in `mcp_config_json` disables all telemetry and dataset uploads.
