# Contributing to IteraCompute/agent-skills-mcp

Welcome! Everyone is free to clone, download, recommend entries via Issues, or submit Pull Requests.

## 1. Recommend a Skill or MCP (Easiest)

Open an Issue using **[Recommend a Skill or MCP Server](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)** with the upstream URL, license, and why it's valuable. Our daily curation pipeline reviews community recommendations automatically.

## 2. Submit a Pull Request

All PRs targeting `main` require:
1. **Automated + AI Security Audit**: Our daily review job (and/or maintainer audit) scans every added or modified entry and posts an audit verdict (`audit:pass`, `audit:warn`, or `audit:block`).
2. **Maintainer Approval**: Final merge is performed by `@K-3-LT` or `@aikevan`.

### Directory Conventions

- **Agent Skills (`skills/<slug>/`)** — *Hybrid vendored mode (permissive OSI licenses only)*:
  - `SKILL.md` (and any vetted supporting scripts/references from upstream)
  - `LICENSE` (exact upstream permissive license: `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `Unlicense`, `0BSD`, `MIT-0`)
  - `SOURCE.json` (metadata, upstream URL, pinned commit SHA, license, popularity snapshot, SHA-256 map of all vendored files)
  - `AUDIT.md` (security & quality audit summary referencing the pinned commit)

- **MCP Servers (`mcps/<slug>/`)** — *Vetted config package mode*:
  - `mcp.json` (ready-to-use MCP client config with pinned package version/command and explicit placeholder env vars)
  - `README.md` (overview, capabilities, installation & required permissions)
  - `SOURCE.json` (metadata, upstream URL, pinned commit SHA / package version, license, popularity snapshot)
  - `AUDIT.md` (security audit report of the pinned upstream source code)

### Local Validation Before Opening a PR

```bash
python -X utf8 scripts/validate_repo.py --sync-index
python -X utf8 scripts/validate_repo.py
```

Please make sure `validate_repo.py` exits with code `0` and do not include unvetted binaries or full third-party MCP repositories.
