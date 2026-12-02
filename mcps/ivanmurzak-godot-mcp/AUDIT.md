# Security & Quality Audit — Godot MCP

- **Upstream**: `IvanMurzak/Godot-MCP` (`.`)
- **Pinned Commit**: `422e70b46bec4972543e1955394d2ac4ac452352`
- **License**: `Apache-2.0`
- **Category**: `game-engine-3d-dev`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1089` (`13,784,246` bytes)
- Findings: `critical: 1`, `high: 253`, `medium: 1`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES` | **Pinned Commit:** `422e70b46bec4972543e1955394d2ac4ac452352` (`v0.45.1`)

**Inspected Files:** `README.md`, `cli/README.md`, `cli/package.json`, `addons/godot_mcp/plugin.cfg`, `addons/godot_mcp/Runtime/GodotMcpRuntime.cs`, `.github/scripts/chain_feed.py`.

**Preflight Findings Disposition:**
- `prompt-injection-silent-exfil` in `addons/godot_mcp/Runtime/GodotMcpRuntime.cs:112`: Benign comment explaining why runtime builds must not auto-load saved editor config (`user://`).
- `unicode-zero-width` (253 hits) in `cli/docs/README.fa.md`: Standard Unicode Right-to-Left Marks (`\u200f`) and Zero-Width Non-Joiners (`\u200c`) in Persian localization docs.
- `bulk-env-access` in `.github/scripts/chain_feed.py:1026`: CI helper cloning `os.environ` to set `NUGET_PACKAGES`.

**Permissions, Env Vars & Caveats:**
- Requires Godot 4.3+ (.NET build) and .NET 8/10 SDK; optional `godot-cli` (`0.45.1`) requires Node.js 22.14+.
- **Privacy/Security Notes:** Defaults to Cloud relay mode via `https://ai-game.dev` (logs request/MCP event metadata for ~90 days, though not scene/source contents); pass `--mode Custom --auth Required --token <token>` for fully offline localhost operation. Also exposes `csharp-exec` (`godot-cli exec`) for arbitrary C# execution inside the Godot editor.
