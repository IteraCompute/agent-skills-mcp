# Security & Quality Audit — KiCAD MCP Server

- **Upstream**: `mixelpixx/KiCAD-MCP-Server` (`.`)
- **Pinned Commit**: `b73ea5a10cd53b5e94a7313c6b9f2ea518bd8035`
- **License**: `MIT`
- **Category**: `eda-pcb-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `545` (`7,655,150` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 5`

## AI Security & Quality Review

## Security Audit: `kicad-mcp-server` (`mixelpixx/KiCAD-MCP-Server`)

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `b73ea5a10cd53b5e94a7313c6b9f2ea518bd8035`
- **Package / Version:** `kicad-mcp@2.9.0` (`package.json`; Python backend `2.4.0` in `pyproject.toml`)

### Inspected Files
- `package.json`, `pyproject.toml`, `README.md`
- `src/index.ts`, `src/server.ts`, `src/kicad-server.ts`, `python/commands/gui_driver.py`

### Preflight Findings Disposition
- **High (`1`) `npm-lifecycle-hook`:** `package.json` defines `"prepare": "npm run build"`, which strictly executes `tsc` to compile TypeScript into `dist/`. No remote scripts or obfuscated loaders.
- **Medium (`3`) `shell-exec-call`:** `src/server.ts` and `src/kicad-server.ts` spawn the bundled `python/kicad_interface.py` worker and invoke `execSync("which python3")` on Linux to resolve the Python interpreter path.
- **Medium (`2`) `bulk-env-access`:** `python/commands/gui_driver.py` inspects `os.environ.get("APPDATA")` to locate local KiCad 3rdparty plugin directories for the opt-in GUI driver; `tests/test_worker_survives_bad_command.py` snapshots `os.environ` in unit tests.

### Permissions, Env Vars & Caveats
- Requires local KiCad 9.0/10.0 (`pcbnew`), Node.js >= 18, and Python >= 3.9, built locally (`npm install && pip install -r requirements.txt && npm run build`).
- Optional env vars: `KICAD_PYTHON`, `LOG_LEVEL`, `KICAD_MCP_OPERATING_MODE` (`readonly` / `manufacturing` / `write`), `KICAD_MCP_TOOLBOXES`, `KICAD_GUI_DRIVER_ENABLE`.
- **Caveat:** `install_gui_driver` writes a localhost-only helper plugin into KiCad's user plugin folder when explicitly invoked, and JLCPCB/parts-registry tools make external API requests when called.
