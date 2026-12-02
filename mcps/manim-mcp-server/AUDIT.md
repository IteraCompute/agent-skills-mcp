# Security & Quality Audit — Manim MCP Server

- **Upstream**: `abhiemj/manim-mcp-server` (`.`)
- **Pinned Commit**: `da23214426a56ce3ba4da39b0718d64cf97cd23c`
- **License**: `MIT`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`518,532` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary (`manim-mcp-server`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `da23214426a56ce3ba4da39b0718d64cf97cd23c`
- **Upstream**: `abhiemj/manim-mcp-server` (no version manifest; MIT license)

#### Inspected Files
- `README.md`, `src/manim_server.py`, `LICENSE.txt`

#### Preflight Findings Disposition
- **No preflight findings** (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).

#### Permissions, Environment & Caveats
- Runs a `FastMCP` stdio server exposing `execute_manim_code` and `cleanup_manim_temp_dir`.
- **Security Caveats**: `execute_manim_code` writes caller-supplied Manim Python code to `src/media/manim_tmp/scene.py` and executes it via `subprocess.run([MANIM_EXECUTABLE, "-p", script_path])` without sandboxing; additionally, `cleanup_manim_temp_dir(directory)` calls `shutil.rmtree(directory)` without path confinement. Run only inside an isolated container/environment and with user confirmation enabled.
- Optional environment variable: `MANIM_EXECUTABLE` (defaults to `manim` on `PATH`).
