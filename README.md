# IteraCompute Agent Skills & MCP Hub

🌐 **English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

A public, security-audited directory of high-rated **AI Agent Skills** and **Model Context Protocol (MCP) servers**, curated daily by [IteraCompute](https://github.com/IteraCompute).

<!-- CATALOG:STATS:START -->
**Live Catalog**: `2` Audited Skills · `2` Audited MCP Servers · `4` Active Sub-Categories (`18` Registered Domains)
<!-- CATALOG:STATS:END -->

> **Security-First Guarantee**: Every Skill and MCP server is scanned both deterministically (`scripts/security_preflight.py`) and line-by-line by an AI security auditor at a **pinned upstream commit/version**, and merged into `main` only after human maintainer review. No entry enters without a dated `AUDIT.md` and `SOURCE.json`.

**Quick Navigation**: [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [Taxonomy & Auto-Categorization](#taxonomy) · [How to Use](#how-to-use) · [Contribute](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills (By Domain)

High-rated Skills with permissive open-source licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`, etc.) are audited file-by-file and **vendored directly** under `skills/<slug>/` with upstream attribution, `LICENSE`, per-file SHA-256 checksums, and `AUDIT.md` — ready to drop straight into your agent's skills folder.

<!-- CATALOG:SKILLS:START -->
**Sub-Categories (click to jump):**

- [🏗️ Architecture & Planning (`1`)](#skills-architecture-planning) — Brainstorming, system design, technical specs, and structured task planning.
- [🐛 Debugging & Testing (`1`)](#skills-debugging-testing) — Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification.

<a id="skills-architecture-planning"></a>
#### 🏗️ Architecture & Planning (1)

_Brainstorming, system design, technical specs, and structured task planning._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers Brainstorming](skills/brainstorming) | Structured pre-implementation design & brainstorming workflow with optional local browser visual companion. | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 Debugging & Testing (1)

_Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers Systematic Debugging](skills/systematic-debugging) | Four-phase root-cause debugging methodology with stack tracing, defense-in-depth, condition-based waiting, and test-polluter bisection. | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |

[↑ Back to Agent Skills Index](#catalog-skills)

<details>
<summary>More registered fine-grained sub-categories ready for curation (16) — click to view or recommend</summary>

New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).

- 🔍 **Code Review & Refactoring** (`code-review-refactoring`) — PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades.
- 🎨 **Frontend & UI Engineering** (`frontend-ui-design`) — Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes.
- 🌐 **Browser Automation** (`browser-automation`) — Headless or interactive browser control, DOM inspection, form flows, and E2E automation.
- 🔎 **Web Search & Scraping** (`web-search-scraping`) — Web search, Markdown extraction, site crawling/mapping, and structured web data collection.
- 🎬 **Video Creation & Editing** (`video-creation`) — AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows.
- 🖼️ **Image Generation & Visual Assets** (`image-generation-design`) — AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows.
- 🎙️ **Audio, Speech & Music** (`audio-speech-music`) — Speech-to-text transcription, TTS synthesis, podcast editing, and audio processing.
- 📝 **Documents, Office & Publishing** (`document-writing-publishing`) — PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing.
- 📚 **Knowledge Base & Collaboration** (`knowledge-base-notes`) — Wikis, note apps, calendars, mail, IM messaging, and team workspace integrations.
- 📊 **Data Analysis & Visualization** (`data-analysis-visualization`) — Exploratory data analysis, BI dashboards, chart generation, and statistical reporting.
- 🗄️ **Databases & Storage** (`database-storage`) — SQL/NoSQL databases, vector stores, object buckets, and cloud file drives.
- ☁️ **DevOps & Cloud Infrastructure** (`devops-cloud-infra`) — Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling.
- 🌿 **Git & Project Management** (`git-project-management`) — GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination.
- 🤖 **AI/ML & Model Operations** (`ai-ml-model-ops`) — Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs.
- 🛡️ **Security & Compliance Audit** (`security-compliance-audit`) — Static analysis, supply-chain auditing, secret scanning, and vulnerability triage.
- 📈 **Finance & Market Research** (`finance-research-quant`) — Financial statements, valuation modeling, market data feeds, and investment research.

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers (By Domain)

High-rated MCP servers are shallow-cloned at a pinned upstream commit/version, audited across source code and dependency manifests, and published under `mcps/<slug>/` as **vetted, version-pinned configuration packages** (`mcp.json`, `README.md`, `SOURCE.json`, `AUDIT.md`).

<!-- CATALOG:MCPS:START -->
**Sub-Categories (click to jump):**

- [🌐 Browser Automation (`1`)](#mcps-browser-automation) — Headless or interactive browser control, DOM inspection, form flows, and E2E automation.
- [🔎 Web Search & Scraping (`1`)](#mcps-web-search-scraping) — Web search, Markdown extraction, site crawling/mapping, and structured web data collection.

<a id="mcps-browser-automation"></a>
#### 🌐 Browser Automation (1)

_Headless or interactive browser control, DOM inspection, form flows, and E2E automation._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Playwright MCP](mcps/playwright-mcp) | Official Microsoft Playwright MCP server enabling browser automation via structured accessibility snapshots. | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 Web Search & Scraping (1)

_Web search, Markdown extraction, site crawling/mapping, and structured web data collection._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Firecrawl MCP Server](mcps/firecrawl-mcp) | Official Firecrawl MCP server for web search, Markdown scraping, crawling, mapping, and document parsing. | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |

[↑ Back to MCP Servers Index](#catalog-mcps)

<details>
<summary>More registered fine-grained sub-categories ready for curation (16) — click to view or recommend</summary>

New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).

- 🏗️ **Architecture & Planning** (`architecture-planning`) — Brainstorming, system design, technical specs, and structured task planning.
- 🐛 **Debugging & Testing** (`debugging-testing`) — Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification.
- 🔍 **Code Review & Refactoring** (`code-review-refactoring`) — PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades.
- 🎨 **Frontend & UI Engineering** (`frontend-ui-design`) — Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes.
- 🎬 **Video Creation & Editing** (`video-creation`) — AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows.
- 🖼️ **Image Generation & Visual Assets** (`image-generation-design`) — AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows.
- 🎙️ **Audio, Speech & Music** (`audio-speech-music`) — Speech-to-text transcription, TTS synthesis, podcast editing, and audio processing.
- 📝 **Documents, Office & Publishing** (`document-writing-publishing`) — PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing.
- 📚 **Knowledge Base & Collaboration** (`knowledge-base-notes`) — Wikis, note apps, calendars, mail, IM messaging, and team workspace integrations.
- 📊 **Data Analysis & Visualization** (`data-analysis-visualization`) — Exploratory data analysis, BI dashboards, chart generation, and statistical reporting.
- 🗄️ **Databases & Storage** (`database-storage`) — SQL/NoSQL databases, vector stores, object buckets, and cloud file drives.
- ☁️ **DevOps & Cloud Infrastructure** (`devops-cloud-infra`) — Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling.
- 🌿 **Git & Project Management** (`git-project-management`) — GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination.
- 🤖 **AI/ML & Model Operations** (`ai-ml-model-ops`) — Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs.
- 🛡️ **Security & Compliance Audit** (`security-compliance-audit`) — Static analysis, supply-chain auditing, secret scanning, and vulnerability triage.
- 📈 **Finance & Market Research** (`finance-research-quant`) — Financial statements, valuation modeling, market data feeds, and investment research.

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## Fine-Grained Taxonomy & Automatic Sync

This hub organizes every entry in two strict levels:
1. **Top Level**: `Agent Skills` (`skills/`) vs. `MCP Servers` (`mcps/`).
2. **Fine-Grained Sub-Domains**: Defined centrally in [`catalog/categories.json`](catalog/categories.json) with four-language labels (`en`, `zh-CN`, `ja`, `ko`). Generic catch-all buckets (`other`, `misc`, `general`) are forbidden by `scripts/validate_repo.py`.
3. **Auto-Creation of New Categories**: Whenever a newly audited Skill or MCP introduces a niche that does not fit an existing fine-grained sub-category, our daily curation job (or PR author) registers a new fine-grained category in `catalog/categories.json` and runs `python -X utf8 scripts/validate_repo.py --sync-index`, immediately updating `catalog/index.json` and all four localized READMEs (`README.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) in lockstep.

---

<a id="how-to-use"></a>
## How to Use

### Install an Agent Skill

Clone this repository or download a specific `skills/<slug>/` directory and copy it into your agent's skills path (for example, `~/.agents/skills/<slug>/` or `.claude/skills/<slug>/`). Always read `AUDIT.md` first for any optional scripts or privacy notes.

### Connect an MCP Server

Open `mcps/<slug>/README.md` and copy the version-pinned configuration from `mcps/<slug>/mcp.json` into your MCP client (Antigravity, Claude Desktop, Cursor, VS Code, Windsurf, etc.), replacing placeholder environment variables with your own credentials.

---

<a id="contribute"></a>
## Community Contributions & Governance

- **Public & Free to Use**: Anyone can clone, download, and use entries under the repository [MIT License](LICENSE) and each vendored Skill's upstream license.
- **Recommend a Skill or MCP**: Open a [Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).
- **Report a Security Concern**: Open a [Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml). See [SECURITY.md](SECURITY.md) for our rejection red lines.
- **Submit a Pull Request**: See [CONTRIBUTING.md](CONTRIBUTING.md). All PRs are scanned before maintainer review and merge (`@K-3-LT`, `@aikevan`).

## Local Verification Tooling

```bash
# Sync catalog/index.json and all 4 multilingual READMEs
python -X utf8 scripts/validate_repo.py --sync-index

# Strict verification (schema, fine-grained categories, licenses, SHA-256, static security, README drift)
python -X utf8 scripts/validate_repo.py

# Run static security preflight against a local candidate directory
python -X utf8 scripts/security_preflight.py /path/to/candidate

# Discover high-rated candidate Skills & MCP servers not yet cataloged
python -X utf8 scripts/discover_candidates.py --limit 10
```
