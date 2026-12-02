# Security & Quality Audit — MCP SSH Manager

- **Upstream**: `bvisible/mcp-ssh-manager` (`.`)
- **Pinned Commit**: `8d20f27f724c4acb1c71ba6b8ed36b5f3ad577d5`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `429` (`8,785,266` bytes)
- Findings: `critical: 2`, `high: 47`, `medium: 1`

## AI Security & Quality Review

# Security Audit: `mcp-ssh-manager`

- **Pinned Commit:** `8d20f27f724c4acb1c71ba6b8ed36b5f3ad577d5`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `server.json`, `README.md`, `CLAUDE.md`, `skills/ssh-manager/SKILL.md`, `cli/install.sh`, `src/index.js`, `src/secret-store.js`, `src/policy.js`, `src/ssh-connection.js`, `src/control-plane.js`, `src/desktop-install.js`

## Preflight Findings Disposition
- **Critical (`rce-pipe-shell` in `CHANGELOG.md:1014`, `rce-powershell-encoded` in `CHANGELOG.md:1465`):** Both are changelog documentation entries—one describing a historical parser fix for cron strings and one documenting `-EncodedCommand` UTF-16LE base64 wrapping for Windows SSH targets (`src/index.js:379-393`). No remote script piping is executed by the server.
- **High (`sensitive-credential-path` across `.env.example`, `.gitignore`, `CHANGELOG.md`, `CLAUDE.md`, `INSTALLATION.md`):** Expected configuration references to user-supplied SSH key paths (`~/.ssh/...`) and local state (`~/.ssh-manager/`).

## Permissions, Vault & Caveats
- Stores optional encrypted passwords/passphrases in `~/.ssh-manager/vault.json` using AES-256-GCM with the master key in macOS Keychain / Linux `secret-tool`, falling back to a `0600` `vault.key` file on Windows/headless hosts.
- Local web control plane binds strictly to `127.0.0.1` with token auth and Host-header DNS-rebinding checks (`src/control-plane.js`).
- **Caveat:** Remote SSH access is inherently high-privilege and defaults to `unrestricted` per server; operators should configure `MODE=readonly` or `restricted` and enable human approval in the control plane for production hosts. Optional `ssh-manager app` desktop installer verifies GitHub release artifacts via SHA-256 and Apple notarization.
