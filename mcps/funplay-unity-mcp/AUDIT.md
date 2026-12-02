# Security & Quality Audit — Funplay MCP for Unity

- **Upstream**: `FunplayAI/funplay-unity-mcp` (`.`)
- **Pinned Commit**: `4e0e53cd949cb315b63158300d6b097488358ada`
- **License**: `MIT`
- **Category**: `game-engine-3d-dev`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `546` (`8,972,263` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `4e0e53cd949cb315b63158300d6b097488358ada`
- **Inspected Files**: `package.json`, `README.md`, `scripts/release.sh`, `.github/workflows/publish-mcp-registry.yml`, `.github/workflows/publish-nuget.yml`, `Editor/MCP/Server/FunplayMCPUpdateChecker.cs`, and targeted security scans across `Editor/**/*.cs`.
- **Preflight Findings Disposition**:
  - `large-non-text-asset` (3 medium findings in `Documentation~/`): `Text+Logo.png` (1.7 MB), `demo.gif` (2.6 MB), and `demo.mp4` (1.0 MB) documentation media assets; no executable payloads.
- **Permissions & Env Vars**: Editor-only Unity package (`com.gamebooom.unity.mcp` v`0.7.9`) exposing a project-scoped Streamable HTTP MCP endpoint on `127.0.0.1:<port>/mcp/project/<project-id>/` (ports 20000-29999). No API keys required.
- **Caveats**: `execute_code` runs in-memory Roslyn-compiled C# inside the Unity Editor with default-on pattern/filesystem safety guards (`ExecuteCodeSafetyPolicy`), which are not a complete OS sandbox. `FunplayMCPUpdateChecker` performs background checks against the GitHub Releases API (`api.github.com`) and requires user confirmation before updating. Note that `scripts/release.sh` and `publish-mcp-registry.yml` reference an external NuGet stdio wrapper (`funplay.unity.mcp` v`0.7.9`) whose source is maintained outside this repository.
