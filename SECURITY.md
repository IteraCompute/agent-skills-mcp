# Security Policy

Every AI Agent Skill and MCP server listed in `IteraCompute/agent-skills-mcp` goes through a two-stage gate before a Pull Request is even proposed:

1. **Deterministic Static Preflight (`scripts/security_preflight.py`)**:
   - Detects invisible / bidirectional / Unicode-tag smuggling characters.
   - Flags prompt-injection patterns and hidden directive blocks.
   - Flags credential/secret access (`.env`, `~/.ssh`, `~/.aws`, browser cookies, API token scraping).
   - Flags remote-code-execution patterns (`curl | sh`, `powershell -enc`, obfuscated `eval`/`base64` loaders, suspicious `preinstall`/`postinstall` hooks).
   - Flags unexpected compiled binaries, suspicious external webhook egress, and missing/incompatible licenses.
   - Generates per-file SHA-256 checksums for tamper detection.
2. **Mandatory AI Line-by-Line Audit & PR Gate**:
   - An AI security auditor reads the actual `SKILL.md`, scripts, dependency manifests, and MCP server source code at a **pinned commit SHA / release version**, documenting concrete findings and required permissions in `AUDIT.md`.
   - Every addition or update enters `main` exclusively through a Pull Request. PRs that pass all deterministic preflight, validation, test, and AI line-by-line audit gates (`audit:pass` / `daily-curation`, scoped to catalog/README files) may be automatically squash-merged by the maintainer-authorized scheduled automation; any PR with warnings (`audit:warn`), blocks (`audit:block`), or changes to tooling/governance files is held for manual review by IteraCompute maintainers (`@K-3-LT`, `@aikevan`).

## Automatic Rejection Red Lines

An entry is immediately rejected and recorded in `catalog/rejected.json` if it exhibits any of the following:
- Prompt injection attempting to override system/user instructions or conceal actions from the user.
- Undisclosed reading or exfiltration of credentials, environment variables, SSH/cloud keys, or unrelated local files.
- Unpinned remote script execution (`curl | sh`, `npx` pointing to typosquatted or unverified packages, obfuscated blobs).
- Unclear or incompatible copyright license when vendoring third-party Skill files.

## Reporting a Vulnerability or Suspicious Entry

If you spot a security issue, compromised upstream package, or suspicious behavior in any listed Skill or MCP:
- Open an issue using the **[Report a Security Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml)** template, OR
- For sensitive/zero-day issues you prefer not to disclose publicly yet, please contact the maintainers via GitHub Security Advisories if enabled, or open a minimal issue requesting private maintainer contact.

## Disclaimer

Security audits inspect a specific **pinned commit/version** at the recorded `audit_date`. Always pin versions when installing MCP packages and review required environment variables/permissions in each entry's `AUDIT.md` before granting tool access in production environments.
