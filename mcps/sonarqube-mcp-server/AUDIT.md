# Security & Quality Audit — SonarQube MCP Server

- **Upstream**: `SonarSource/sonarqube-mcp-server` (`.`)
- **Pinned Commit**: `21ee80322c8ec1761eba27c5aee62c062600441b`
- **License**: `PROPRIETARY`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `586` (`3,599,123` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

### Audit Summary (`sonarqube-mcp-server`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `21ee80322c8ec1761eba27c5aee62c062600441b`
- **Upstream**: `SonarSource/sonarqube-mcp-server` (v1.33.0 / Docker image tag `1.33.0.5260`, proprietary SSALv1 license)

#### Inspected Files
- `server.json`, `Dockerfile`, `gradle.properties`, `build.gradle.kts`
- `scripts/docker-entrypoint.sh`, `scripts/install-certificates.sh`, `README.md`

#### Preflight Findings Disposition
- **High (`compiled-binary-file`)** — `gradle/wrapper/gradle-wrapper.jar` (49,154 bytes): Expected standard Gradle wrapper binary in a Java/Gradle repository; no hidden payloads or malicious hooks found.

#### Permissions, Environment & Caveats
- Requires `SONARQUBE_TOKEN` (required) and either `SONARQUBE_ORG` (SonarQube Cloud) or `SONARQUBE_URL` (SonarQube Server / US Cloud).
- The official `Dockerfile` downloads pinned artifacts (`sonarqube-mcp-server-1.33.0.5260.jar`, `sonar-context-augmentation-linux-*-0.28.0.8184.tar.gz`) from `binaries.sonarsource.com` over HTTPS and grants `appuser` passwordless `sudo` solely for `/usr/sbin/update-ca-certificates`.
- Uses Sonar Source-Available License Version 1 (`PROPRIETARY`), not an OSI open-source license.
