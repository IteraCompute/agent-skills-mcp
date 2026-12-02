# Security & Quality Audit — BurpMCP-Ultra

- **Upstream**: `Cy-S3c/BurpMCP-Ultra` (`.`)
- **Pinned Commit**: `0f1b9afdc079a5b853c2671fe655c0886d74df71`
- **License**: `MIT`
- **Category**: `penetration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `207` (`1,646,065` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `0f1b9afdc079a5b853c2671fe655c0886d74df71`
- **Inspected Files**: `README.md`, `CHANGELOG.md`, `build.gradle.kts`, `configs/setup.sh`, `configs/mcp-claude-code-direct.json`, `docs/SECURITY.md`, `docs/security-and-capability-review.md`
- **Preflight Disposition**:
  - `1 high` (`compiled-binary-file`): `gradle/wrapper/gradle-wrapper.jar` (43,583 bytes) is the standard Gradle wrapper JAR used by `./gradlew shadowJar` to compile the extension; no unexpected executables or backdoors found.
- **Required Permissions / Env Vars**: Requires Burp Suite Professional (JDK 17+ to build), loads as a Burp extension JAR, and requires the per-install Bearer token shown in the Burp `BurpMCP-Ultra > Server` UI tab (`Authorization: Bearer <token>` on `http://127.0.0.1:9876/`).
- **Caveats**: Exposes 149/150 offensive web-security tools (active scanner, fuzzer, raw HTTP, race conditions, JWT/IDOR, Collaborator OOB, proxy history). Use strictly on authorized targets; keep default loopback bind (`127.0.0.1`), `mcp_allow_destructive=false`, `mcp_allow_remote_bind=false`, and enable `mcp_scope_mode=enforce` when appropriate.
