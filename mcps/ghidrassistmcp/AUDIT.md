# Security & Quality Audit — GhidrAssistMCP

- **Upstream**: `symgraph/GhidrAssistMCP` (`.`)
- **Pinned Commit**: `9c8d8256e3f99e0aae8067a4f09eec40838d0a4d`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `173` (`1,877,802` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security Audit: ghidrassistmcp

- **Pinned Commit**: `9c8d8256e3f99e0aae8067a4f09eec40838d0a4d`
- **Verdict**: `PASS_WITH_NOTES`
- **Package Version**: `3.1.0` (`build.gradle`, `README.md`)
- **Inspected Files**: `build.gradle`, `extension.properties`, `gradle/wrapper/gradle-wrapper.properties`, `README.md`, `src/main/java/ghidrassistmcp/GhidrAssistMCPServer.java`

### Preflight Findings Disposition
- **1x High `compiled-binary-file`** (`gradle/wrapper/gradle-wrapper.jar`, 48,462 bytes): Verified as the standard Gradle Wrapper launcher referenced by `gradle/wrapper/gradle-wrapper.properties` (pinned to Gradle `9.6.1` with `distributionSha256Sum`). Users who prefer not to run the checked-in wrapper JAR can build with a locally installed Gradle 9.6.1 binary or install the signed/released extension ZIP.

### Permissions, Environment Variables & Caveats
- **Env Vars**: `GHIDRA_INSTALL_DIR` (build-time path to Ghidra 12.0–12.2 installation), optional `GHIDRA_USER_EXTENSIONS_DIR`.
- **Caveats**: Requires Ghidra 12.0–12.2 with Java 25+ and runs inside the Ghidra JVM (GUI or `analyzeHeadless`), exposing Streamable HTTP (`http://127.0.0.1:8080/mcp`) and SSE (`http://127.0.0.1:8080/sse`) with an Origin check and no bearer token authentication; keep bound to `localhost`/`127.0.0.1`. High-impact tools (`import_file`, `export_program`, and 5 Ghidra script tools) are disabled by default.
