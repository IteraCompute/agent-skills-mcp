# IteraCompute Agent Skills & MCP Hub

A public, security-audited collection of high-rated **AI Agent Skills** and **Model Context Protocol (MCP) servers**, curated daily by [IteraCompute](https://github.com/IteraCompute).

> **Security-First Guarantee**: Every Skill and MCP server in this repository is scanned both statically (`scripts/security_preflight.py`) and line-by-line by an AI security auditor at a **pinned upstream commit/version**, and merged only after human maintainer review. No entry enters `main` without a dated `AUDIT.md` and `SOURCE.json`.

## Distribution Model

- **Agent Skills (`skills/<slug>/`)**: High-rated Skills with permissive open-source licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`, etc.) are audited file-by-file and **vendored directly** with original attribution, `LICENSE`, per-file SHA-256 checksums, and `AUDIT.md` — ready to copy straight into your agent's skills folder.
- **MCP Servers (`mcps/<slug>/`)**: High-rated MCP servers are shallow-cloned at a pinned commit/version, audited across source code & dependency manifests, and published here as **vetted, ready-to-use configuration packages** (`mcp.json`, `README.md`, `SOURCE.json`, `AUDIT.md`) so you can install cleanly without bloated third-party repo copies.

## Catalog

### Vetted Agent Skills

<!-- CATALOG:SKILLS:START -->
| Name | Summary | License | Stars | Audit | Path |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers Brainstorming](skills/brainstorming) | Structured pre-implementation design & brainstorming workflow with optional local browser visual companion. | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |
| [Superpowers Systematic Debugging](skills/systematic-debugging) | Four-phase root-cause debugging methodology with stack tracing, defense-in-depth, condition-based waiting, and test-polluter bisection. | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
<!-- CATALOG:SKILLS:END -->

### Vetted MCP Servers

<!-- CATALOG:MCPS:START -->
| Name | Summary | License | Stars | Audit | Path |
| --- | --- | --- | ---: | --- | --- |
| [Playwright MCP](mcps/playwright-mcp) | Official Microsoft Playwright MCP server enabling browser automation via structured accessibility snapshots. | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |
| [Firecrawl MCP Server](mcps/firecrawl-mcp) | Official Firecrawl MCP server for web search, Markdown scraping, crawling, mapping, and document parsing. | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |
<!-- CATALOG:MCPS:END -->

## How to Use

### Use a Skill

Clone this repository or download a specific `skills/<slug>/` folder and place it in your agent's skills directory (for example, `~/.agents/skills/<slug>/` or `.claude/skills/<slug>/`). Always check `AUDIT.md` for any required tools or permissions.

### Use an MCP Server

Open `mcps/<slug>/README.md` and copy the pinned configuration from `mcps/<slug>/mcp.json` into your MCP client config (Claude Desktop, Cursor, Antigravity, VS Code, etc.), then fill in any documented environment variables.

## Community Contributions & Governance

- **Download & Use**: Public repository — anyone can clone, download, and use freely under the repository MIT License and each vendored Skill's upstream license.
- **Recommend a Skill or MCP**: Open a [Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).
- **Report a Security Concern**: Open a [Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml).
- **Submit a PR**: See [CONTRIBUTING.md](CONTRIBUTING.md). All PRs are scanned before maintainer review and merge (`@K-3-LT`, `@aikevan`).

## Local Verification Tooling

```bash
# Validate repository schema, licenses, SHA-256 integrity, and static security rules
python -X utf8 scripts/validate_repo.py

# Regenerate catalog/index.json and README.md catalog tables
python -X utf8 scripts/validate_repo.py --sync-index

# Run static security preflight against a local candidate directory
python -X utf8 scripts/security_preflight.py /path/to/candidate

# Discover high-rated candidate Skills & MCP servers not yet cataloged
python -X utf8 scripts/discover_candidates.py --limit 10
```
