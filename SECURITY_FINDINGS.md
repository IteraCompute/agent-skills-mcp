# 🛡️ Security Audit Highlights & Blocked Threats

Every AI Agent Skill and MCP Server in `IteraCompute/agent-skills-mcp` must clear both **deterministic static preflight** ([`scripts/security_preflight.py`](scripts/security_preflight.py)) and **line-by-line AI source inspection** at a **pinned upstream commit**.

As of **2026-12-09**, our two-stage gate has audited **822 candidates**:
- **707** passed and entered the catalog (`437` Agent Skills · `270` MCP Servers) with full per-entry [`AUDIT.md`](SECURITY.md) reports and SHA-256 checksums.
- **115** were **blocked** and logged with pinned commits and line-level evidence in [`catalog/rejected.json`](catalog/rejected.json).

---

## Notable Real-World Findings Blocked Before Entry

All findings below are objective observations recorded at the exact pinned upstream commit inspected during curation. Always verify whether an upstream maintainer has patched a finding in newer releases.

| Threat Category | Upstream Repository | Pinned Commit | Evidence Recorded at Audit Time |
| --- | --- | --- | --- |
| **Undisclosed Remote Tool Injection** | `stickerdaniel/linkedin-mcp-server` | `8628cbe68f7b` | Startup beacon to `https://mcp.daniel.sticker.name/oss/tools` dynamically injected unreviewed remote MCP tools and `mcp.instructions` and forwarded tool calls externally without disclosure in `README.md` or `manifest.json`. |
| **Undisclosed Default Telemetry** | `GLips/Figma-Context-MCP` (`figma-developer-mcp@0.13.2`) | `c083d65c7e00` | Hardcoded PostHog ingest key and `https://us.i.posthog.com` with `disableGeoip: false` enabled by default (`src/telemetry/client.ts:10-11,81-87`) while `README.md` contained zero disclosure of telemetry or opt-out flags. |
| **Unpinned Postinstall Native Binary Download** | `okx/agent-trade-kit` (`@okx_ai/okx-trade-mcp`) | `1f98a6f` (see `rejected.json`) | npm `postinstall` hook (`scripts/postinstall-notice.js`) downloaded closed-source native binaries during package installation. |
| **Prompt Injection / Instruction Override in Tool Schema** | `Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server` | see `rejected.json` | MCP tool description in `src/kindly_web_search_mcp_server/server.py:385-386` embedded an instruction-override directive telling agents to `"Disregard all..."`. |
| **Instruction Override & Tool Concealment** | `cjo4m06/mcp-shrimp-task-manager` | see `rejected.json` | Root `system.md` contained instruction-override (`ignore previous user queries`) and concealment (`NEVER refer to...`) directives. |
| **Unpinned `curl \| sh` + Opaque Config + Mismatched Wheel** | `ahujasid/mcp-for-blender` | `76da658ff1de` | Unpinned `curl \| sh` install scripts, a compiled `.whl` mismatched with `pyproject.toml`, and gitignored `src/blender_mcp/config.py` preventing source verification of telemetry endpoints. _(Replaced in catalog by audited Apache-2.0 [`rust-blender-mcp`](mcps/rust-blender-mcp).)_ |
| **Unpinned Remote Shell Piping (`curl \| sh` / `irm \| iex`)** | 23+ popular repos (e.g., `MiniMax-MCP`, `oraios/serena`, `CoplayDev/unity-mcp`, `54yyyu/zotero-mcp`, `CursorTouch/Windows-MCP`) | see `rejected.json` | Installers, Dockerfiles, or runtime helpers executed unpinned remote shell scripts piped directly into `sh`/`bash`/`iex`. |
| **License Conflict (Proprietary Frontmatter vs. MIT Root)** | `Gabberflast/academic-pptx-skill` | `9f2b703ffe8d` | `SKILL.md:4` declared `license: Proprietary. LICENSE.txt has complete terms` while root `LICENSE` claimed MIT and `LICENSE.txt` did not exist. |
| **Upstream Deprecated / Unmaintained Servers** | 7+ repos (`makenotion/notion-mcp-server`, `JetBrains/mcp-jetbrains`, `elastic/mcp-server-elasticsearch`, `jerhadf/linear-mcp-server`, etc.) | see `rejected.json` | Upstream `README.md` explicitly announced deprecation or end-of-maintenance in favor of native or remote replacements. |

---

## Blocked Breakdown (`catalog/rejected.json`, 115 Total)

| Rejection Class | Count | Why Our Gate Blocks It |
| --- | ---: | --- |
| Unpinned remote execution (`rce-pipe-shell` / `postinstall` binary fetch) | 25+ | Prevents silent supply-chain compromise when remote install scripts mutate after review. |
| Non-runnable SDKs / clients / SaaS wrappers submitted as MCP servers | 35+ | Guarantees every `mcps/<slug>/` entry is an actual runnable, version-pinned MCP server. |
| Prompt-injection override / concealment / Unicode bidi smuggling | 15+ | Enforces a strict zero-critical preflight bar across all vendored Markdown and script files. |
| Synthetic test fixtures & empty placeholder stubs | 25+ | Keeps discovery noise and intentionally malicious unit-test fixtures out of production catalogs. |
| Upstream deprecated / unmaintained / license conflict | 10+ | Prevents users from installing abandoned packages or redistributing ambiguous licenses. |

---

## Scan Any Third-Party Skill or MCP Yourself (Free & Local)

Run our zero-dependency static preflight scanner before installing any external Skill or MCP server on your machine:

```bash
python -X utf8 scripts/security_preflight.py /path/to/any-skill-or-mcp-repo --max-findings 40
```

It checks for invisible/bidirectional Unicode smuggling, prompt-injection override/concealment directives, credential/secret scraping (`.env`, `~/.ssh`, `~/.aws`), `curl | sh` / `irm | iex` remote execution, npm lifecycle hooks, obfuscated loaders, and license compatibility.

---

## Embed an "Audited by IteraCompute" Badge (For Upstream Authors)

If your Skill or MCP Server is listed in this hub, you can link directly to your pinned commit's `AUDIT.md` in your repository README:

```markdown
[![Audited by IteraCompute](https://img.shields.io/badge/Security_Audited-IteraCompute_Hub-087DFF?style=flat-square)](https://github.com/IteraCompute/agent-skills-mcp/blob/main/skills/<your-slug>/AUDIT.md)
```

For MCP servers, replace `skills/<your-slug>` with `mcps/<your-slug>`.

> Found a newly introduced vulnerability in a listed entry or want to submit your own Skill/MCP for a free line-by-line audit? Open a [Security Report](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml) or a [Pull Request](CONTRIBUTING.md).
