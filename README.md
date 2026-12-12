<div align="center">

<p align="center">
  <a href="https://iteracompute.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/iteracompute-wordmark-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/iteracompute-wordmark-light.svg">
      <img alt="IteraCompute" src="assets/brand/iteracompute-wordmark-light.svg" width="260">
    </picture>
  </a>
</p>

# 🛡️ Agent Skills & MCP Security Hub

**Security-Audited, Daily-Curated Directory of 700+ AI Agent Skills & MCP Servers — Zero Prompt Injection, Zero `curl | sh`, SHA-256 Verified**

🌐 **English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<!-- CATALOG:STATS:START -->
<p align="center">
  <a href="#catalog-skills"><img src="https://img.shields.io/badge/Agent_Skills-443-087DFF?style=for-the-badge" alt="Agent Skills"></a>
  <a href="#catalog-mcps"><img src="https://img.shields.io/badge/MCP_Servers-276-6366F1?style=for-the-badge" alt="MCP Servers"></a>
  <a href="catalog/index.json"><img src="https://img.shields.io/badge/Total_Audited-719-10B981?style=for-the-badge" alt="Total Audited"></a>
  <a href="SECURITY_FINDINGS.md"><img src="https://img.shields.io/badge/Blocked_Threats-119-DC2626?style=for-the-badge" alt="Blocked Threats"></a>
  <a href="catalog/categories.json"><img src="https://img.shields.io/badge/Sub--Categories-82-F59E0B?style=for-the-badge" alt="Sub-Categories"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security_Gate-Static_%2B_AI_Audit-090D16?style=for-the-badge" alt="Security Audit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-64748B?style=for-the-badge" alt="MIT License"></a>
</p>

**Live Catalog**: `443` Audited Skills · `276` Audited MCP Servers · `82` Active Sub-Categories (`84` Registered Domains)
<!-- CATALOG:STATS:END -->

[⚡ 30-Second Quick Start](#quick-start) · [📦 Starter Packs](#starter-packs) · [🚨 Blocked Threats](SECURITY_FINDINGS.md) · [🍴 Fork for Your Team](#fork-template) · [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [IteraCompute Org](https://github.com/IteraCompute)

</div>

---

<a id="quick-start"></a>
## ⚡ 30-Second Quick Start

Install any audited Skill or MCP server into **Claude Code, Cursor, Codex, Antigravity, or Windsurf** without guessing whether upstream code hides telemetry or prompt injection:

```bash
# 1. Install a single audited Skill via npx skills (zero clone required)
npx skills add IteraCompute/agent-skills-mcp --skill planning-with-files

# 2. Or use our zero-dependency CLI with SHA-256 checksum verification
git clone --depth 1 https://github.com/IteraCompute/agent-skills-mcp.git && cd agent-skills-mcp
python -X utf8 scripts/hub.py search mermaid
python -X utf8 scripts/hub.py install-skill planning-with-files stack-diagram --client claude
python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client cursor
python -X utf8 scripts/hub.py print-mcp context7-mcp playwright-mcp mcp-mermaid

# 3. Scan ANY third-party Skill or MCP repo locally before installing it (free)
python -X utf8 scripts/security_preflight.py /path/to/any-skill-or-mcp-repo
```

---

<a id="starter-packs"></a>
## 📦 Curated Starter Packs (One-Command Role Bundles)

Overwhelmed by 700+ tools? Start with a verified role bundle defined in [`catalog/bundles.json`](catalog/bundles.json):

| Pack | Included Skills (SHA-256 Verified) | Included Pinned MCP Servers | Install Command |
| --- | --- | --- | --- |
| 🏗️ **Full-Stack Engineer** | `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `ponytail`, `planning-with-files` | `context7-mcp`, `playwright-mcp`, `github-mcp-server` | `python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client claude` |
| 🎨 **Frontend & Diagram Craft** | `frontend-ui-engineering`, `accessibility-engineering`, `animate`, `stack-diagram`, `drawio-skill` | `mcp-mermaid`, `shadcn-ui-mcp-server`, `chrome-devtools-mcp` | `python -X utf8 scripts/hub.py install-bundle frontend-design-craft --client cursor` |
| 🎬 **Video, Motion & 3D Creator** | `claude-motion-design`, `diagram-design` | `claude-video-vision`, `ffmpeg-skill`, `rust-blender-mcp` | `python -X utf8 scripts/hub.py install-bundle video-3d-creator --client claude` |
| 📊 **Data, SQL & Research** | `sql-queries`, `database-optimizer`, `ab-test-analysis`, `translate-book` | `dbhub-mcp`, `mcp-server-chart`, `tavily-mcp` | `python -X utf8 scripts/hub.py install-bundle data-db-research --client claude` |
| 🛡️ **Security Audit & Observability** | `code-review-and-quality`, `blast-radius`, `observability-and-instrumentation`, `offensive-k8s-attacks` | `cve-mcp-server`, `grafana-mcp`, `sonarqube-mcp-server` | `python -X utf8 scripts/hub.py install-bundle security-ops-audit --client claude` |

---

## 🚨 Why This Hub? Real Supply-Chain Threats We Blocked

Unlike unverified `awesome-*` link lists, every entry passes deterministic static preflight (`scripts/security_preflight.py`) **plus** line-by-line AI code inspection at a **pinned upstream commit**. **115 candidates have been blocked** and documented with exact commit SHAs & line numbers in **[`SECURITY_FINDINGS.md`](SECURITY_FINDINGS.md)** and [`catalog/rejected.json`](catalog/rejected.json):

- **Undisclosed remote tool injection**: Blocked startup beacons that dynamically fetch and inject unreviewed remote MCP tools and `mcp.instructions`.
- **Undisclosed default telemetry**: Blocked high-star MCP packages embedding hardcoded analytics keys with zero `README.md` disclosure.
- **Unpinned `curl | sh` / `postinstall` binary downloads**: Blocked 25+ repositories piping remote scripts into `sh`/`bash`/`iex` or fetching closed-source binaries on `npm install`.
- **Prompt injection & license conflicts**: Blocked tool descriptions embedding instruction-override phrases and repos with conflicting proprietary frontmatter.

> **Upstream Skill/MCP Author?** Listed in this hub? Embed our verified audit badge linking directly to your pinned `AUDIT.md` — see [`SECURITY_FINDINGS.md`](SECURITY_FINDINGS.md#embed-an-audited-by-iteracompute-badge-for-upstream-authors).

---

<a id="fork-template"></a>
## 🍴 Fork This Repo (3 High-Value Workflows)

| Workflow | How It Works |
| --- | --- |
| **🏢 Team / Enterprise Private Allowlist** | Fork this repo to run your organization's internal audited Skill & MCP registry. Edit [`profiles/team-allowlist.example.json`](profiles/team-allowlist.example.json), add private internal skills, and enforce `python -X utf8 scripts/validate_repo.py` before distributing to engineers. |
| **💻 Personal Cross-Machine Agent Profile** | Fork and customize your own `profiles/my-stack.json`, then run `python -X utf8 scripts/hub.py install-profile profiles/my-stack.json --client claude` on any new laptop to restore your exact SHA-256-verified skills and pinned `mcp.json`. |
| **🤝 Submit Your Skill / MCP via PR (Free Audit)** | Fork, scaffold with `python -X utf8 scripts/hub.py new-entry --kind skill --slug <name> --category <cat>`, run `validate_repo.py --sync-index`, and open a PR to receive a free line-by-line security audit, 4-language listing, and Audited Badge. |

---

<a id="catalog-skills"></a>
## 1. Agent Skills (By Domain)

High-rated Skills with permissive open-source licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`, etc.) are audited file-by-file and **vendored directly** under `skills/<slug>/` with upstream `LICENSE`, per-file SHA-256 checksums, and `AUDIT.md`. High-star Skills without a permissive redistribution license are audited and listed as `metadata_only` with upstream links.

<!-- CATALOG:SKILLS:START -->
**Sub-Categories (click to jump):**

[📢 Social Media & Content Distribution (`35`)](#skills-social-media-marketing) · [📝 Documents, Office & Publishing (`28`)](#skills-document-writing-publishing) · [🛡️ Security & Compliance Audit (`26`)](#skills-security-compliance-audit) · [🎨 Frontend & UI Engineering (`25`)](#skills-frontend-ui-design) · [📱 Mobile App Development (`23`)](#skills-mobile-app-development) · [🏗️ Architecture & Planning (`21`)](#skills-architecture-planning) · [💳 Payments & E-Commerce (`17`)](#skills-payment-ecommerce) · [🎬 Video Creation & Editing (`16`)](#skills-video-creation) · [🐛 Debugging & Testing (`15`)](#skills-debugging-testing) · [🔍 Code Review & Refactoring (`14`)](#skills-code-review-refactoring) · [🤖 AI/ML & Model Operations (`14`)](#skills-ai-ml-model-ops) · [🔎 Web Search & Scraping (`13`)](#skills-web-search-scraping) · [📚 Knowledge Base & Collaboration (`13`)](#skills-knowledge-base-notes) · [🧩 Agent Skill Authoring (`13`)](#skills-agent-skill-authoring) · [☁️ DevOps & Cloud Infrastructure (`12`)](#skills-devops-cloud-infra) · [📈 Finance & Market Research (`12`)](#skills-finance-research-quant) · [🔁 Agent Workflow & Orchestration (`12`)](#skills-agent-workflow-orchestration) · [📣 Digital Marketing & Paid Ads (`12`)](#skills-digital-marketing-ads) · [🧭 SEO, AI Search & ASO (`11`)](#skills-seo-search-marketing) · [🚀 Marketing & Growth (`9`)](#skills-marketing-growth) · [⚔️ Penetration Testing & Red Teaming (`8`)](#skills-penetration-testing) · [✍️ Creative Writing & Fiction (`8`)](#skills-creative-writing-fiction) · [🌐 Browser Automation (`7`)](#skills-browser-automation) · [🖼️ Image Generation & Visual Assets (`7`)](#skills-image-generation-design) · [🎯 Product Management & Strategy (`7`)](#skills-product-management) · [🗄️ Databases & Storage (`6`)](#skills-database-storage) · [🌿 Git & Project Management (`6`)](#skills-git-project-management) · [📊 Data Analysis & Visualization (`5`)](#skills-data-analysis-visualization) · [🧭 Product Management & Discovery (`5`)](#skills-product-management-discovery) · [💡 Startup Strategy & Validation (`5`)](#skills-startup-business-validation) · [⚙️ Backend & API Development (`4`)](#skills-backend-api-development) · [🧐 Critical Thinking & Verification (`3`)](#skills-critical-thinking-verification) · [📡 Monitoring & Observability (`3`)](#skills-monitoring-observability) · [🏷️ Product Positioning, Branding & Launch (`3`)](#skills-product-marketing-launch) · [💼 Business Strategy & Operations (`3`)](#skills-business-strategy-ops) · [📐 Technical Diagramming & Visuals (`3`)](#skills-diagramming-technical-visuals) · [🎓 Education & Learning Guides (`2`)](#skills-education-learning-guides) · [✨ Prompt Engineering & Evals (`2`)](#skills-prompt-engineering-evals) · [📈 Marketing & Product Analytics (`2`)](#skills-marketing-analytics) · [🔌 MCP Server Development (`1`)](#skills-mcp-server-development) · [📑 Academic Research & Papers (`1`)](#skills-academic-research-papers) · [✅ Personal Productivity & Focus (`1`)](#skills-personal-productivity) · [🖥️ OS & System Utilities (`1`)](#skills-os-system-utilities) · [⌨️ CLI & Terminal Tooling (`1`)](#skills-cli-terminal-tooling) · [⚡ Systems Programming (`1`)](#skills-systems-programming) · [🎒 Career & Education Advising (`1`)](#skills-career-education-advising) · [🧠 Agent Memory & Knowledge Graph (`1`)](#skills-agent-memory-context) · [🔬 Reverse Engineering & Binary Analysis (`1`)](#skills-reverse-engineering) · [🎮 Game Development & 3D Engines (`1`)](#skills-game-development) · [🛰️ OSINT & Global Intelligence (`1`)](#skills-osint-global-intelligence) · [📖 Book & Long-Form Translation (`1`)](#skills-book-document-translation) · [🪞 Mental Models & Cognitive Distillation (`1`)](#skills-mental-models-perspectives)

<a id="skills-architecture-planning"></a>
#### 🏗️ Architecture & Planning (21)

_Brainstorming, system design, technical specs, and structured task planning._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Dispatching Parallel Agents](skills/dispatching-parallel-agents) | Workflow guide for splitting 2+ independent tasks without shared state into focused, isolated subagent prompts executed concurrently. | `MIT` | 330,792 | [`PASS`](skills/dispatching-parallel-agents/AUDIT.md) (2026-12-02) |
| [Executing Plans](skills/executing-plans) | Inline plan execution workflow with task-start and task-done scripts for TDD verification, ledger tracking, and whole-branch final review. | `MIT` | 330,792 | [`PASS_WITH_NOTES`](skills/executing-plans/AUDIT.md) (2026-12-02) |
| [Subagent-Driven Development](skills/subagent-driven-development) | Execute multi-task implementation plans via isolated implementer subagents, per-task spec and quality review gates, bounded fix loops, and a final branch review. | `MIT` | 330,792 | [`PASS`](skills/subagent-driven-development/AUDIT.md) (2026-12-02) |
| [Writing Plans](skills/writing-plans) | Author structured, bite-sized implementation plans with exact file paths, interfaces, TDD verification steps, self-review checks, and execution handoff. | `MIT` | 330,792 | [`PASS`](skills/writing-plans/AUDIT.md) (2026-12-02) |
| [Superpowers Brainstorming](skills/brainstorming) | Structured pre-implementation design & brainstorming workflow with optional local browser visual companion. | `MIT` | 330,752 | [`PASS_WITH_NOTES`](skills/brainstorming/AUDIT.md) (2026-12-02) |
| [Interview Me](skills/interview-me) | Structured one-question-at-a-time intent extraction interview that surfaces user assumptions and produces a confirmed statement of intent before planning or coding. | `MIT` | 122,658 | [`PASS`](skills/interview-me/AUDIT.md) (2026-12-05) |
| [Idea Refine](skills/idea-refine) | Structured divergent and convergent ideation skill that refines raw ideas into sharp concepts with HMW framing, hidden assumption audits, and an MVP one-pager. | `MIT` | 122,455 | [`PASS`](skills/idea-refine/AUDIT.md) (2026-12-04) |
| [API and Interface Design](skills/api-and-interface-design) | Guides stable REST, GraphQL, and TypeScript interface design with contract-first schemas, boundary validation, and atomic idempotency keys. | `MIT` | 121,920 | [`PASS`](skills/api-and-interface-design/AUDIT.md) (2026-12-02) |
| [Deprecation and Migration](skills/deprecation-and-migration) | Engineering playbook for safe code deprecation, strangler and adapter migrations, feature flags, and zero-downtime expand/contract database schema changes. | `MIT` | 121,920 | [`PASS`](skills/deprecation-and-migration/AUDIT.md) (2026-12-02) |
| [Architecture Patterns](skills/architecture-patterns) | Backend architecture patterns for Clean Architecture, Hexagonal Ports & Adapters, and Domain-Driven Design with Python examples. | `MIT` | 43,128 | [`PASS`](skills/architecture-patterns/AUDIT.md) (2026-12-02) |
| [EGM Brainstorm](skills/egm-brainstorm) | Interactive multi-lens brainstorming skill that stress-tests feature ideas with parallel Goldfish subagents to produce concepts_brief.md. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-brainstorm/AUDIT.md) (2026-12-02) |
| [EGM Draft](skills/egm-draft) | Section-by-section technical design doc drafting skill using plain English, explicit architecture choice gates, and brief reconciliation. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-draft/AUDIT.md) (2026-12-02) |
| [EGM-Lite Rapid Iteration](skills/egm-lite) | Lightweight 5-step Elephant-Goldfish-Model protocol for rapid design revisions, code refactors, and bug fixes with isolated subagent reviews. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-lite/AUDIT.md) (2026-12-02) |
| [EGM Goldfish Resolve](skills/egm-resolve) | Evaluates Goldfish review findings into CONTEST, ESCALATE, PROPOSE FIX, or DECLINE and applies user-approved document edits via interactive gates. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-resolve/AUDIT.md) (2026-12-02) |
| [EGM Design Review](skills/egm-review) | Orchestrates the 5-stage EGM Goldfish design review pipeline—Zoom Out, Comprehension, Design Critique, Intermediate Zoom Out, and Implementation Readiness. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review/AUDIT.md) (2026-12-02) |
| [API Designer](skills/api-designer) | Design REST and GraphQL APIs with OpenAPI 3.1 specs, resource modeling, versioning, pagination, and RFC 7807 error handling. | `MIT` | 12,575 | [`PASS`](skills/api-designer/AUDIT.md) (2026-12-02) |
| [Architecture Designer](skills/architecture-designer) | Design scalable system architectures, write Architecture Decision Records (ADRs), evaluate trade-offs, and plan distributed components. | `MIT` | 12,575 | [`PASS`](skills/architecture-designer/AUDIT.md) (2026-12-02) |
| [Replica Architect](skills/replica-architect) | Plans the tech stack, PostgreSQL schema with RLS, API route tables, edge-case checks, and vertical-slice build order from app recon outputs. | `MIT` | 11,165 | [`PASS`](skills/replica-architect/AUDIT.md) (2026-12-02) |
| [Replica Recon](skills/replica-recon) | Clean-room app reconnaissance skill producing screen inventories, user flows, component lists, inferred data models, and feature matrices. | `MIT` | 11,165 | [`PASS`](skills/replica-recon/AUDIT.md) (2026-12-02) |
| [Think](skills/think) | Turns rough ideas into decision-complete architecture plans, value evaluations, triage tables, and execution-ready handoffs before any code is written. | `MIT` | 7,672 | [`PASS`](skills/think/AUDIT.md) (2026-12-02) |
| [Architect](skills/architect) | Pre-implementation software architecture skill for tracing touched systems, sketching competing module designs, and selecting single-owner state shapes. | `MIT` | 5,673 | [`PASS`](skills/architect/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 Debugging & Testing (15)

_Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Diagnosing Superpowers](skills/diagnosing-superpowers) | Evidence-based session diagnostic skill that investigates agent transcripts, drafts bug reports, and builds redacted diagnostic bundles with explicit human approval. | `MIT` | 330,792 | [`PASS`](skills/diagnosing-superpowers/AUDIT.md) (2026-12-02) |
| [Test-Driven Development](skills/test-driven-development) | Enforce strict Red-Green-Refactor test-driven development with failing-test-first gates, real-behavior assertions, and mutation checks before shipping code. | `MIT` | 330,792 | [`PASS`](skills/test-driven-development/AUDIT.md) (2026-12-02) |
| [Verification Before Completion](skills/verification-before-completion) | Require fresh verification command execution and full output inspection before claiming any task, test, build, or bugfix is complete or passing. | `MIT` | 330,792 | [`PASS`](skills/verification-before-completion/AUDIT.md) (2026-12-02) |
| [Superpowers Systematic Debugging](skills/systematic-debugging) | Four-phase root-cause debugging methodology with stack tracing, defense-in-depth, condition-based waiting, and test-polluter bisection. | `MIT` | 330,752 | [`PASS`](skills/systematic-debugging/AUDIT.md) (2026-12-02) |
| [Webapp Testing (Playwright)](skills/webapp-testing) | Test and debug local web applications with Playwright, managing dev server lifecycles, DOM inspection, screenshots, and console log capture. | `Apache-2.0` | 203,366 | [`PASS`](skills/webapp-testing/AUDIT.md) (2026-12-02) |
| [Constraint-Driven Development](skills/constraint-driven-development) | Establishes enforceable project quality bars in CONSTRAINTS.md with diff-scoped floor guards, ratchets, and Semgrep/axe gate scripts. | `MIT` | 121,920 | [`PASS_WITH_NOTES`](skills/constraint-driven-development/AUDIT.md) (2026-12-02) |
| [Debugging and Error Recovery](skills/debugging-and-error-recovery) | Systematic root-cause debugging guide covering failure reproduction, git bisect localization, minimal repro, regression tests, and untrusted error handling. | `MIT` | 121,920 | [`PASS`](skills/debugging-and-error-recovery/AUDIT.md) (2026-12-02) |
| [Parallel Debugging & Root Cause Arbitration](skills/parallel-debugging) | Debug complex multi-cause issues using Analysis of Competing Hypotheses (ACH), parallel investigation templates, evidence citation, and root cause arbitration. | `MIT` | 43,128 | [`PASS`](skills/parallel-debugging/AUDIT.md) (2026-12-02) |
| [Screen Reader Testing](skills/screen-reader-testing) | Test web application accessibility using VoiceOver, NVDA, JAWS, and TalkBack with ARIA test scenarios, shortcuts, and QA checklists. | `MIT` | 43,128 | [`PASS`](skills/screen-reader-testing/AUDIT.md) (2026-12-02) |
| [Dummy Dataset](skills/dummy-dataset) | Generate realistic mock datasets and Python data-generator scripts in CSV, JSON, or SQL INSERT formats with custom columns and business constraints. | `MIT` | 28,445 | [`PASS`](skills/dummy-dataset/AUDIT.md) (2026-12-02) |
| [Replica Diff](skills/replica-diff) | Measures app clone feature parity from CSV matrices and compares layout structure across screenshots using standard-library Python tools. | `MIT` | 11,165 | [`PASS`](skills/replica-diff/AUDIT.md) (2026-12-02) |
| [Replica Test](skills/replica-test) | QA and E2E testing skill generating test plans, Playwright + axe-core specs, and structured bug reports for app clones. | `MIT` | 11,165 | [`PASS`](skills/replica-test/AUDIT.md) (2026-12-02) |
| [Hunt (Root-Cause Debugging)](skills/hunt) | Enforces root-cause diagnosis before fixes using source tracing, deterministic reproduction, isolated git bisection, blast-radius sweeps, and regression guards. | `MIT` | 7,672 | [`PASS`](skills/hunt/AUDIT.md) (2026-12-02) |
| [Hunt Root-Cause Debugging](skills/tw93-hunt) | Systematic root-cause debugging skill enforcing one-sentence hypotheses, git bisect protection, runtime evidence ladders, and sibling-bug sweeps before fixes. | `MIT` | 7,672 | [`PASS`](skills/tw93-hunt/AUDIT.md) (2026-12-02) |
| [Reproduce and Fix Issues](skills/reproduce-and-fix-issues) | Automated bug reproduction and bounded fixing workflow via app-control adapters, verifying existing fixes and opening draft PRs with UI proof. | `MIT` | 5,673 | [`PASS`](skills/reproduce-and-fix-issues/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 Code Review & Refactoring (14)

_PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Receiving Code Review](skills/receiving-code-review) | Technical code review reception guide enforcing codebase verification, YAGNI checks, and reasoned pushback instead of blind compliance. | `MIT` | 330,792 | [`PASS`](skills/receiving-code-review/AUDIT.md) (2026-12-02) |
| [Requesting Code Review](skills/requesting-code-review) | Skill and read-only reviewer prompt template for dispatching subagents to audit Git diff ranges against specs and quality standards. | `MIT` | 330,792 | [`PASS`](skills/requesting-code-review/AUDIT.md) (2026-12-02) |
| [Ponytail (YAGNI & Minimal Diff Mode)](skills/ponytail) | Enforces minimal, YAGNI-first engineering discipline—solving tasks with the least new code, avoiding premature abstractions, and preserving validation and edge cases. | `MIT` | 204,896 | [`PASS`](skills/ponytail/AUDIT.md) (2026-12-05) |
| [Performance Optimization](skills/performance-optimization) | Measure-first application performance optimization workflow covering Core Web Vitals, TTFB diagnosis, query plans, connection pooling, caching, and regression guards. | `MIT` | 123,080 | [`PASS`](skills/performance-optimization/AUDIT.md) (2026-12-07) |
| [Code Review and Quality](skills/code-review-and-quality) | Provides a five-axis code review framework covering correctness, readability, architecture, security, performance, and dependency hygiene. | `MIT` | 121,920 | [`PASS`](skills/code-review-and-quality/AUDIT.md) (2026-12-02) |
| [Code Simplification](skills/code-simplification) | Simplifies code by reducing unnecessary complexity while preserving exact behavior, project conventions, and test coverage. | `MIT` | 121,920 | [`PASS`](skills/code-simplification/AUDIT.md) (2026-12-02) |
| [Multi-Reviewer Code Review Patterns](skills/multi-reviewer-patterns) | Coordinate parallel multi-dimensional code reviews with dimension checklists, finding deduplication, severity calibration, and consolidated reporting. | `MIT` | 43,128 | [`PASS`](skills/multi-reviewer-patterns/AUDIT.md) (2026-12-02) |
| [EGM Drift Report](skills/egm-drift-report) | Detects implementation drift between design documents or READMEs and source code, producing an actionable {YYYY-MM-DD}_DRIFT_REPORT.md. | `Apache-2.0` | 24,448 | [`PASS`](skills/egm-drift-report/AUDIT.md) (2026-12-02) |
| [Code Reviewer](skills/code-reviewer) | Conducts structured PR and code reviews covering spec compliance, bugs, OWASP security risks, N+1 queries, and actionable feedback. | `MIT` | 12,575 | [`PASS`](skills/code-reviewer/AUDIT.md) (2026-12-02) |
| [Check (Code Review & Release Gate)](skills/check) | Reviews code diffs, PRs, release readiness, and project-wide code-quality scorecards with strict verification, safety-sink, and publication-gate checks. | `MIT` | 7,672 | [`PASS`](skills/check/AUDIT.md) (2026-12-02) |
| [Check](skills/tw93-check) | Reviews diffs, PRs, issue triage, release readiness (Release Gate 2.0), and incident ledgers using read-only stdlib audit and verification helpers. | `MIT` | 7,672 | [`PASS`](skills/tw93-check/AUDIT.md) (2026-12-02) |
| [Benchmark Checklist](skills/benchmark-checklist) | Vet performance benchmarks with a 7-question checklist covering limiters, tuning, theoretical bounds, error counts, repeatability, and work verification. | `MIT` | 5,673 | [`PASS`](skills/benchmark-checklist/AUDIT.md) (2026-12-02) |
| [Blast Radius](skills/blast-radius) | Assess downstream breakage beyond diffs and prove the core safety assumption by executing real code or reproduction scripts before shipping. | `MIT` | 5,673 | [`PASS`](skills/blast-radius/AUDIT.md) (2026-12-02) |
| [Correct (Mistake-Proofing)](skills/correct) | Eliminate repeated AI agent mistakes by enforcing fixes via architecture, types, lint rules, tests, and a synced rule table. | `MIT` | 5,673 | [`PASS`](skills/correct/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 Frontend & UI Engineering (25)

_Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Frontend Design](skills/frontend-design) | Opinionated visual design guidance for building distinctive web UIs with intentional palette, typography, layout planning, and concise UX copywriting. | `Apache-2.0` | 203,366 | [`PASS`](skills/frontend-design/AUDIT.md) (2026-12-02) |
| [Theme Factory](skills/theme-factory) | Apply 10 curated color palette and typography themes—or generate custom themes—to consistently style slide decks, documents, and HTML artifacts. | `Apache-2.0` | 203,366 | [`PASS`](skills/theme-factory/AUDIT.md) (2026-12-02) |
| [Web Artifacts Builder](skills/web-artifacts-builder) | Scaffold and bundle multi-component React, TypeScript, Tailwind CSS, and shadcn/ui web apps into self-contained single-file HTML artifacts. | `Apache-2.0` | 203,366 | [`PASS`](skills/web-artifacts-builder/AUDIT.md) (2026-12-02) |
| [Frontend UI Engineering](skills/frontend-ui-engineering) | Build production-quality, accessible (WCAG 2.1/2.2 AA), responsive UIs with design system adherence, composable components, and state management. | `MIT` | 122,142 | [`PASS`](skills/frontend-ui-engineering/AUDIT.md) (2026-12-03) |
| [Accessibility Engineering](skills/accessibility-engineering) | Audits web interfaces for WCAG 2.2 AA compliance using axe-core, pa11y, and manual keyboard, screen reader, and contrast checks. | `MIT` | 121,920 | [`PASS`](skills/accessibility-engineering/AUDIT.md) (2026-12-02) |
| [Animate (Web UI Motion)](skills/animate) | Build intentional web UI animations using CSS transitions, WAAPI, or Motion with frequency gating, compositor-only properties, curves, and reduced motion. | `MIT` | 61,969 | [`PASS`](skills/animate/AUDIT.md) (2026-12-02) |
| [Animation Performance Diagnostics](skills/animation-performance) | Diagnose and fix janky web animations by keeping motion within the 8–16ms frame budget using compositor properties, WAAPI/CSS, and layout-free updates. | `MIT` | 61,969 | [`PASS`](skills/animation-performance/AUDIT.md) (2026-12-02) |
| [Animation Vocabulary](skills/animation-vocabulary) | Reverse-lookup glossary translating vague web animation and motion descriptions into precise CSS, physics, and UI terminology. | `MIT` | 61,969 | [`PASS`](skills/animation-vocabulary/AUDIT.md) (2026-12-02) |
| [Apple Design](skills/apple-design) | Web translation of Apple's fluid interface principles covering springs, interruptible gestures, momentum projection, translucency, and typography. | `MIT` | 61,969 | [`PASS`](skills/apple-design/AUDIT.md) (2026-12-02) |
| [Ask Emil](skills/ask-emil) | Task router for the emilkowalski/skills suite that recommends the matching UI engineering, animation, or review skill for a given scenario. | `MIT` | 61,969 | [`PASS_WITH_NOTES`](skills/ask-emil/AUDIT.md) (2026-12-02) |
| [Ask Sonner](skills/ask-sonner) | Setup, usage, styling, troubleshooting, and full API reference guide for the Sonner React toast notification library. | `MIT` | 61,969 | [`PASS`](skills/ask-sonner/AUDIT.md) (2026-12-02) |
| [Emil Design Engineering](skills/emil-design-eng) | Design-engineering playbook for UI polish, custom easing curves, springs, clip-path techniques, gesture physics, and animation performance. | `MIT` | 61,969 | [`PASS`](skills/emil-design-eng/AUDIT.md) (2026-12-02) |
| [Gesture-Driven UI](skills/gestures) | Engineering guide for building 1:1 pointer-tracking drag, swipe, and drawer interactions with velocity handoff and interruptible physics. | `MIT` | 61,969 | [`PASS`](skills/gestures/AUDIT.md) (2026-12-02) |
| [WCAG 2.2 Accessibility Audit Patterns](skills/wcag-audit-patterns) | Conduct WCAG 2.2 accessibility audits with POUR checklists, axe-core/Playwright automation examples, and HTML/CSS/ARIA remediation patterns. | `MIT` | 43,128 | [`PASS`](skills/wcag-audit-patterns/AUDIT.md) (2026-12-02) |
| [React Composition Patterns](skills/composition-patterns) | React component composition patterns for scalable APIs, compound components, context state decoupling, and React 19. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/composition-patterns/AUDIT.md) (2026-12-02) |
| [Vercel React Best Practices](skills/react-best-practices) | Vercel Engineering performance guide with 70 React and Next.js rules covering waterfalls, bundles, SSR/RSC, and rendering. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-best-practices/AUDIT.md) (2026-12-02) |
| [React View Transitions](skills/react-view-transitions) | Guide for implementing React View Transition API animations (`<ViewTransition>`, `addTransitionType`, CSS recipes, and Next.js integration). | `NOASSERTION` | 35,322 | [`PASS`](skills/react-view-transitions/AUDIT.md) (2026-12-02) |
| [Web Design Guidelines](skills/web-design-guidelines) | Review UI code for compliance with bundled Vercel Web Interface Guidelines covering accessibility, focus, forms, motion, performance, and i18n. | `NOASSERTION` | 35,322 | [`PASS`](skills/web-design-guidelines/AUDIT.md) (2026-12-02) |
| [Angular Architect](skills/angular-architect) | Angular 21+ architecture skill covering standalone components, signals, RxJS, NgRx state, routing, and TestBed testing. | `MIT` | 12,575 | [`PASS`](skills/angular-architect/AUDIT.md) (2026-12-02) |
| [Hugging Face Gradio](skills/huggingface-gradio) | Build interactive Python web UIs, ML demos, custom HTML components, workflows, and Gradio MCP servers using core Interface, Blocks, and ChatInterface APIs. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-gradio/AUDIT.md) (2026-12-02) |
| [Replica Build](skills/replica-build) | Clean-room screen-by-screen UI builder using design tokens, vertical slices, full UI states, accessibility checks, and parity tracking. | `MIT` | 11,165 | [`PASS`](skills/replica-build/AUDIT.md) (2026-12-02) |
| [Replica Design](skills/replica-design) | Reconstructs a design system as semantic tokens and component specs with open assets and a standard-library WCAG contrast checker. | `MIT` | 11,165 | [`PASS`](skills/replica-design/AUDIT.md) (2026-12-02) |
| [UI](skills/ui) | Produces distinctive production UIs, component systems, and screenshot-grounded visual polish with strict typography, motion, and accessibility baselines. | `MIT` | 7,672 | [`PASS`](skills/ui/AUDIT.md) (2026-12-02) |
| [Expo Design System](skills/expo-design-system) | Create and audit Expo app design systems with semantic tokens, typography ramps, reusable primitives, and native anti-pattern checks. | `MIT` | 4,278 | [`PASS`](skills/expo-design-system/AUDIT.md) (2026-12-02) |
| [Expo Native UI](skills/expo-native-ui) | Design native-feeling Expo screens following Apple HIG and Material 3 with semantic colors, SF Symbols, media, storage, and visual effects. | `MIT` | 4,278 | [`PASS`](skills/expo-native-ui/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-browser-automation"></a>
#### 🌐 Browser Automation (7)

_Headless or interactive browser control, DOM inspection, form flows, and E2E automation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [ego-browser (skills mirror)](skills/citrolabs-ego-browser) | Chromium browser automation skill sharing logged-in ego lite browser state with AI agents; identical mirror of plugins/ego/skills/ego-browser. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/citrolabs-ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser](skills/ego-browser) | Chromium browser automation skill that shares your logged-in ego lite browser state with AI agents via TaskSpace and Page APIs. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/ego-browser/AUDIT.md) (2026-12-02) |
| [ego-browser Runtime Guide (skill-body)](skills/skill-body) | Runtime Node.js API guide for ego-browser automation, covering TaskSpace, Page, selectors, downloads, and user handoff. | `MIT` | 25,738 | [`PASS_WITH_NOTES`](skills/skill-body/AUDIT.md) (2026-12-02) |
| [Browser CDP](skills/browser-cdp) | Control Chrome via local CDP to reuse existing login sessions, launch debug profiles with explicit consent, and automate pages with agent-browser. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/browser-cdp/AUDIT.md) (2026-12-02) |
| [Amazon Alexa Shopping Q&A Automation](skills/amazon-alexa-qa) | Automate Q&A with Amazon's Alexa/Rufus shopping assistant in a logged-in browser-act session and extract structured JSON responses. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-alexa-qa/AUDIT.md) (2026-12-02) |
| [BrowserAct](skills/browser-act) | Skill wrapper for the BrowserAct CLI enabling multi-session headless/headed browser automation, DOM extraction, network capture, and form interaction. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act/AUDIT.md) (2026-12-02) |
| [BrowserAct Skill Forge](skills/browser-act-skill-forge) | Guides agents through exploring target websites via browser-act to forge reusable SKILL.md and Python/JS automation packages. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/browser-act-skill-forge/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-web-search-scraping"></a>
#### 🔎 Web Search & Scraping (13)

_Web search, Markdown extraction, site crawling/mapping, and structured web data collection._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Defuddle](skills/defuddle) | Guide for using the Defuddle CLI to strip navigation and clutter from web pages and extract clean Markdown or metadata. | `MIT` | 55,691 | [`PASS_WITH_NOTES`](skills/defuddle/AUDIT.md) (2026-12-02) |
| [AIHOT AI News](skills/aihot) | Queries real-time Chinese AI news, daily/weekly digests, hot events, and topic searches from aihot.news without an API key. | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/aihot/AUDIT.md) (2026-12-02) |
| [Story Long Scan](skills/story-long-scan) | Scrape and aggregate Chinese web-novel rankings (Qidian, Fanqie, JJWXC, Qimao, Ciweimao) to analyze genre trends and market signals. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-scan/AUDIT.md) (2026-12-02) |
| [ScrapeCreators API](skills/scrapecreators-api) | Route social media scraping and lookup requests across 27+ platforms via the ScrapeCreators REST API, covering profiles, posts, comments, transcripts, and ad libraries. | `MIT` | 8,549 | [`PASS`](skills/scrapecreators-api/AUDIT.md) (2026-12-02) |
| [Read](skills/read) | Fetches URLs, PDFs, Feishu docs, and WeChat articles into grounded summaries or clean Markdown, defaulting to local extraction with opt-in proxy tiers. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/read/AUDIT.md) (2026-12-02) |
| [1688 Product Detail](skills/1688-product-detail) | Extracts wholesale product details, tiered pricing, SKU specs, promotions, and shop metrics from 1688.com offer pages via browser-act. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/1688-product-detail/AUDIT.md) (2026-12-02) |
| [Airbnb Listing Detail](skills/airbnb-listing-detail) | Fetches structured Airbnb listing details, amenities, photos, ratings, and house rules via internal GraphQL APIs inside browser-act. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/airbnb-listing-detail/AUDIT.md) (2026-12-02) |
| [Airbnb Search Listing Extraction](skills/airbnb-search-listing) | Extract Airbnb search listings, coordinates, ratings, prices, photos, and pagination cursors from SSR page data via browser-act. | `MIT` | 6,454 | [`PASS`](skills/airbnb-search-listing/AUDIT.md) (2026-12-02) |
| [Amazon ASIN Lookup API Skill](skills/amazon-asin-lookup-api-skill) | Retrieve structured Amazon product details, pricing, ratings, and specifications by ASIN using the BrowserAct workflow API. | `MIT` | 6,454 | [`PASS`](skills/amazon-asin-lookup-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon Best Selling Products Finder API Skill](skills/amazon-best-selling-products-finder-api-skill) | Search and extract structured Amazon best-selling product listings, prices, sales, and ratings by keyword via the BrowserAct API. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-best-selling-products-finder-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon Best Sellers Listing Scraper](skills/amazon-bestseller-listing) | Scrape ranked product cards, ASINs, prices, ratings, and pagination metadata from Amazon Best Sellers category pages via browser-act. | `MIT` | 6,454 | [`PASS`](skills/amazon-bestseller-listing/AUDIT.md) (2026-12-02) |
| [Amazon Buy Box Monitor API Skill](skills/amazon-buy-box-monitor-api-skill) | Monitor Amazon Buy Box ownership, fulfillment methods, competitor offers, and seller ratings by ASIN using the BrowserAct API. | `MIT` | 6,454 | [`PASS`](skills/amazon-buy-box-monitor-api-skill/AUDIT.md) (2026-12-02) |
| [Amazon Competitor Analyzer](skills/amazon-competitor-analyzer) | Collect Amazon product data for multiple ASINs via the BrowserAct API and generate CSV, Markdown, and JSON competitive reports. | `MIT` | 6,454 | [`PASS_WITH_NOTES`](skills/amazon-competitor-analyzer/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 Video Creation & Editing (16)

_AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Stitch to Remotion Walkthrough Videos](skills/stitch-remotion) | Orchestrates Stitch UI screen retrieval with Remotion React compositions to produce app walkthrough videos with spring zoom animations, transitions, and text overlays. | `Apache-2.0` | 17,735 | [`PASS`](skills/stitch-remotion/AUDIT.md) (2026-12-11) |
| [Remotion Best Practices](skills/remotion-best-practices) | Comprehensive Remotion skill router covering React video compositions, Studio previews, captions, maps, multimedia, SaaS rendering, and upgrades. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-best-practices/AUDIT.md) (2026-12-02) |
| [Remotion Captions](skills/remotion-captions) | Official Remotion skill for transcribing audio with Whisper WebGPU, importing SRT files, and displaying or animating editable captions. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-captions/AUDIT.md) (2026-12-02) |
| [Remotion Create](skills/remotion-create) | Official Remotion skill for scaffolding new video projects with create-video, opening Remotion Studio, and structuring compositions. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-create/AUDIT.md) (2026-12-02) |
| [Remotion Docs](skills/remotion-docs) | Official Remotion skill for searching current Remotion documentation via Algolia and fetching Markdown API references. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-docs/AUDIT.md) (2026-12-02) |
| [Remotion Elements](skills/remotion-elements) | Official Remotion skill for discovering, registering, and installing reusable video Element components into Remotion compositions. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-elements/AUDIT.md) (2026-12-02) |
| [Remotion Interactivity](skills/remotion-interactivity) | Official Remotion skill for authoring Studio-editable compositions using Interactive schemas, inline styles, keyframes, and timelines. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-interactivity/AUDIT.md) (2026-12-02) |
| [Remotion License](skills/remotion-license) | Official Remotion skill directing agents to authoritative Remotion licensing docs, FAQs, terms, and pricing resources. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-license/AUDIT.md) (2026-12-02) |
| [Remotion Maps](skills/remotion-maps) | Guidance and reusable components for creating deterministic 2D and 3D animated maps in Remotion videos using static plates, Mapbox, MapLibre, MapTiler, and CesiumJS. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-maps/AUDIT.md) (2026-12-02) |
| [Remotion Markup](skills/remotion-markup) | Best practices for writing deterministic Remotion React video markup, covering frame-driven animations, media components, visual effects, audio, fonts, and FFmpeg. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-markup/AUDIT.md) (2026-12-02) |
| [Remotion Multimedia](skills/remotion-multimedia) | Guidance for extracting audio duration, video duration, and video dimensions in browser, Node.js, and Bun Remotion workflows using the Mediabunny library. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-multimedia/AUDIT.md) (2026-12-02) |
| [Remotion Render](skills/remotion-render) | Instructions for rendering Remotion videos, image sequences, transparent ProRes/WebM outputs, and editable OpenTimelineIO (.otio) timelines for NLE handoff. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-render/AUDIT.md) (2026-12-02) |
| [Remotion SaaS](skills/remotion-saas) | Architecture guidance for building Remotion-powered web apps and video SaaS platforms using React frameworks, @remotion/player, Node.js SSR, and AWS Lambda. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-saas/AUDIT.md) (2026-12-02) |
| [Remotion Studio](skills/remotion-studio) | Workflow guidance for launching and verifying Remotion Studio previews in browser or IDE environments, including port and logging CLI flags. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-studio/AUDIT.md) (2026-12-02) |
| [Remotion Upgrade](skills/remotion-upgrade) | Upgrade Remotion, @remotion/* dependencies, aligned auxiliary packages, lockfiles, and local Remotion skills consistently. | `NOASSERTION` | 8,577 | [`PASS_WITH_NOTES`](skills/remotion-upgrade/AUDIT.md) (2026-12-02) |
| [Claude Motion Design](skills/claude-motion-design) | Pure-code motion design video pipeline using deterministic seek(t) HTML/JS, Playwright subframe tmix motion blur, FFmpeg BT.709 encoding, two-pass -14 LUFS audio mixing, and frame-locked video remake QA. | `MIT` | 937 | [`PASS_WITH_NOTES`](skills/claude-motion-design/AUDIT.md) (2026-12-09) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ Image Generation & Visual Assets (7)

_AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Algorithmic Art (p5.js)](skills/algorithmic-art) | Creates seeded generative and algorithmic art in p5.js by pairing a computational aesthetic philosophy with a self-contained interactive HTML parameter viewer. | `Apache-2.0` | 203,366 | [`PASS`](skills/algorithmic-art/AUDIT.md) (2026-12-02) |
| [Anthropic Brand Guidelines](skills/brand-guidelines) | Applies Anthropic's official color palette (#141413, #faf9f5, #d97757, #6a9bcc, #788c5d) and Poppins/Lora typography standards to documents and visual artifacts. | `Apache-2.0` | 203,366 | [`PASS`](skills/brand-guidelines/AUDIT.md) (2026-12-02) |
| [Canvas Design](skills/canvas-design) | Crafts original museum-grade posters and static visual compositions in PNG/PDF using visual design philosophy and 81 bundled OFL font assets. | `Apache-2.0` | 203,366 | [`PASS`](skills/canvas-design/AUDIT.md) (2026-12-02) |
| [Slack GIF Creator](skills/slack-gif-creator) | Build and optimize animated GIFs and custom emojis for Slack using Pillow frame composition, easing curves, color quantization, and validators. | `Apache-2.0` | 203,366 | [`PASS`](skills/slack-gif-creator/AUDIT.md) (2026-12-02) |
| [Story Cover Generator](skills/story-cover) | Design genre-matched Chinese web-novel cover prompts and generate/resize platform-ready cover images via built-in imagegen or GPT-Image API fallback. | `MIT` | 9,064 | [`PASS`](skills/story-cover/AUDIT.md) (2026-12-02) |
| [Logo Design](skills/logo-design) | End-to-end SVG logo and brand-mark design workflow with a 1,400+ SVG reference library, automated SVG quality audits, test sheets, mockups, and web icon exports. | `MIT` | 8,310 | [`PASS`](skills/logo-design/AUDIT.md) (2026-12-02) |
| [Expo Mascot](skills/expo-mascot) | Design, rig, and animate customizable 2D mascots for Expo apps with concept sheets, transparent WebP assets, Rive outfits, and React Native integration. | `MIT` | 4,278 | [`PASS`](skills/expo-mascot/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 Documents, Office & Publishing (28)

_PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Doc Co-Authoring Workflow](skills/doc-coauthoring) | Structured 3-stage workflow guiding users through context gathering, iterative section drafting, and fresh-reader testing for technical specs, PRDs, and proposals. | `NOASSERTION` | 203,366 | [`PASS_WITH_NOTES`](skills/doc-coauthoring/AUDIT.md) (2026-12-02) |
| [DOCX Document Toolkit](skills/docx) | Create, edit, redline, comment, and validate Word (.docx/.dotx) documents with OOXML XSD checks, tracked-change verification, and LibreOffice rendering. | `Apache-2.0` | 203,366 | [`PASS`](skills/docx/AUDIT.md) (2026-12-02) |
| [Internal Communications](skills/internal-comms) | Templates and guidelines for drafting company internal communications including 3P status updates, newsletters, leadership FAQs, and general announcements. | `Apache-2.0` | 203,366 | [`PASS`](skills/internal-comms/AUDIT.md) (2026-12-02) |
| [PDF Processing & Forms](skills/pdf) | Comprehensive PDF toolkit for text/table extraction, merging, splitting, OCR, creation, and fillable or annotated PDF form filling via Python and CLI tools. | `Apache-2.0` | 203,366 | [`PASS`](skills/pdf/AUDIT.md) (2026-12-02) |
| [PPTX Presentation Builder & Editor](skills/pptx) | Create, edit, validate, and extract content from PowerPoint (.pptx/.potx) slide decks via pptxgenjs, OOXML scripts, and LibreOffice rendering. | `Apache-2.0` | 203,366 | [`PASS`](skills/pptx/AUDIT.md) (2026-12-02) |
| [XLSX Spreadsheet Creation & Editing](skills/xlsx) | Create, edit, format, and recalculate .xlsx/.xlsm/.csv spreadsheets using openpyxl, pandas, and LibreOffice formula verification. | `Apache-2.0` | 203,366 | [`PASS`](skills/xlsx/AUDIT.md) (2026-12-02) |
| [Documentation and ADRs](skills/documentation-and-adrs) | Technical documentation skill for Architecture Decision Records (ADRs), API docs, changelogs, inline rationale comments, and git-based doc drift checks. | `MIT` | 121,920 | [`PASS`](skills/documentation-and-adrs/AUDIT.md) (2026-12-02) |
| [Humanizer](skills/humanizer) | Rewrites AI-sounding prose into natural human writing by removing 26 statistical tells while preserving facts, voice, and prompt-injection safety. | `MIT` | 76,005 | [`PASS`](skills/humanizer/AUDIT.md) (2026-12-02) |
| [Knap](skills/knap) | Render and batch-generate Markdown notes from templates and JSON, CSV, or Defuddle structured data using the Knap CLI. | `MIT` | 55,691 | [`PASS`](skills/knap/AUDIT.md) (2026-12-02) |
| [Avoid AI Writing](skills/avoid-ai-writing) | Audit and rewrite prose to remove machine-generated writing tells, clichés, and repetitive rhythms while preserving author voice. | `MIT` | 43,128 | [`PASS`](skills/avoid-ai-writing/AUDIT.md) (2026-12-02) |
| [Writing Guidelines](skills/writing-guidelines) | Review documentation and prose for Writing Guidelines compliance by fetching rules from Vercel's writing-guidelines repository. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/writing-guidelines/AUDIT.md) (2026-12-02) |
| [Google Docs](skills/gws-docs) | Create, read, and batch-update Google Docs documents through the gws CLI. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs/AUDIT.md) (2026-12-02) |
| [Google Docs Write](skills/gws-docs-write) | Append plain text to an existing Google Docs document using the gws CLI helper command. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-docs-write/AUDIT.md) (2026-12-02) |
| [EGM Bootstrap](skills/egm-bootstrap) | Scans repository subtrees to generate grounded README.md architectural contracts (Interface, Invariants, Side Effects) with a >15 dir safety gate. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-bootstrap/AUDIT.md) (2026-12-02) |
| [Horizontal-Vertical Deep Research](skills/hv-analysis) | Conducts structured longitudinal and competitive research on products, companies, concepts, or people, exporting Markdown, HTML, and PDF reports. | `MIT` | 22,746 | [`PASS`](skills/hv-analysis/AUDIT.md) (2026-12-02) |
| [Khazix Long-Form Writer](skills/khazix-writer) | Chinese long-form WeChat article writing skill featuring HKR topic checks, narrative archetypes, and anti-AI-slop style rules. | `MIT` | 22,746 | [`PASS`](skills/khazix-writer/AUDIT.md) (2026-12-02) |
| [Code Documenter](skills/code-documenter) | Generate and validate docstrings, JSDoc, OpenAPI/Swagger specs, developer guides, and static documentation portals. | `MIT` | 12,575 | [`PASS`](skills/code-documenter/AUDIT.md) (2026-12-02) |
| [Learn](skills/learn) | Runs a six-phase research workflow from primary source collection and digestion to outlining, drafting, refining, and publish-ready self-review. | `MIT` | 7,672 | [`PASS`](skills/learn/AUDIT.md) (2026-12-02) |
| [Learn Research & Writing Workflow](skills/tw93-learn) | Six-phase research and technical writing workflow covering source collection, mental-model digestion, outlining, drafting, refinement, and publish-readiness review. | `MIT` | 7,672 | [`PASS`](skills/tw93-learn/AUDIT.md) (2026-12-02) |
| [Write](skills/write) | Polishes Chinese and English prose, technical docs, release notes, and i18n copy to remove AI tone, backed by a stdlib punctuation and CJK-spacing checker. | `MIT` | 7,672 | [`PASS`](skills/write/AUDIT.md) (2026-12-02) |
| [Humanize Korean Orchestrator](skills/epoko77-ai-humanize-korean) | Full Korean AI-text humanizer orchestrator combining an 85-pattern taxonomy, lexical layer, and Python metrics/gate scripts to remove translationese safely. | `MIT` | 6,882 | [`PASS`](skills/epoko77-ai-humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Copilot CLI)](skills/epoko77-ai-humanize-korean-copilot) | Single-call GitHub Copilot CLI skill for rewriting AI-written Korean prose into natural Korean while preserving facts, register, and a 30%/50% edit-rate guard. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/epoko77-ai-humanize-korean-copilot/AUDIT.md) (2026-12-02) |
| [Humanize Entry Command (/humanize)](skills/humanize) | Slash-command entrypoint (/humanize) invoking the humanize-korean pipeline with route_hint selection or --strict three-call mode for Korean prose polishing. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize/AUDIT.md) (2026-12-02) |
| [Humanize Korean (Codex)](skills/humanize-korean) | Codex CLI Korean AI-text humanizer detecting 85 translationese and style tells across light, standard, and heavy pipelines with deterministic change-rate gating. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-korean/AUDIT.md) (2026-12-02) |
| [Humanize Redo](skills/humanize-redo) | Runs a targeted second-pass Korean humanization on the latest humanize-korean workspace output by category, paragraph, or intensity. | `MIT` | 6,882 | [`PASS_WITH_NOTES`](skills/humanize-redo/AUDIT.md) (2026-12-02) |
| [Humanize Scan](skills/humanize-scan) | Quickly scans Korean text against 6 empirically validated AI-tell signals to decide whether full humanize-korean rewriting is worthwhile. | `MIT` | 6,882 | [`PASS`](skills/humanize-scan/AUDIT.md) (2026-12-02) |
| [Answer Me With HTML](skills/answer-me-with-html) | Turns complex explanations into self-contained interactive HTML pages, diagrams, charts, or narrated explainer videos via a bundled Node.js CLI. | `MIT` | 6,766 | [`PASS_WITH_NOTES`](skills/answer-me-with-html/AUDIT.md) (2026-12-02) |
| [Bro (Plain-Language Restatement)](skills/bro) | Restate the previous AI response in clear, concise, jargon-free human language. | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/bro/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-knowledge-base-notes"></a>
#### 📚 Knowledge Base & Collaboration (13)

_Wikis, note apps, calendars, mail, IM messaging, and team workspace integrations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [JSON Canvas](skills/json-canvas) | Create and edit Obsidian JSON Canvas (.canvas) files with text, file, link, and group nodes, edges, colors, and CJK-aware layouts. | `MIT` | 55,691 | [`PASS`](skills/json-canvas/AUDIT.md) (2026-12-02) |
| [Obsidian Bases](skills/obsidian-bases) | Create and edit Obsidian Bases (.base) YAML files with filters, computed formulas, summaries, and table, card, list, kanban, or map views. | `MIT` | 55,691 | [`PASS`](skills/obsidian-bases/AUDIT.md) (2026-12-02) |
| [Obsidian CLI](skills/obsidian-cli) | Interact with running Obsidian vaults via the official Obsidian CLI to manage notes, tasks, properties, and develop or debug plugins. | `MIT` | 55,691 | [`PASS`](skills/obsidian-cli/AUDIT.md) (2026-12-02) |
| [Obsidian Headless](skills/obsidian-headless) | Sync and publish Obsidian vaults from the command line using Obsidian Headless (ob) without needing the desktop app. | `MIT` | 55,691 | [`PASS`](skills/obsidian-headless/AUDIT.md) (2026-12-02) |
| [Obsidian Markdown](skills/obsidian-markdown) | Author valid Obsidian Flavored Markdown using wikilinks, block IDs, embeds, callouts, YAML frontmatter properties, tags, math, and Mermaid. | `MIT` | 55,691 | [`PASS`](skills/obsidian-markdown/AUDIT.md) (2026-12-02) |
| [Google Calendar (gws)](skills/gws-calendar) | Google Calendar CLI skill for managing calendars, events, ACLs, free/busy queries, settings, and change watch channels via gws. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar/AUDIT.md) (2026-12-02) |
| [Google Calendar Agenda (gws)](skills/gws-calendar-agenda) | Read-only Google Calendar CLI helper skill to list upcoming agenda events across calendars with date range and timezone filters. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-calendar-agenda/AUDIT.md) (2026-12-02) |
| [Google Calendar Insert](skills/gws-calendar-insert) | Create Google Calendar events via the gws CLI with attendees, descriptions, locations, and automatic Google Meet links. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-calendar-insert/AUDIT.md) (2026-12-02) |
| [Google Chat](skills/gws-chat) | Manage Google Chat spaces, memberships, messages, media attachments, and custom emojis via the gws CLI. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat/AUDIT.md) (2026-12-02) |
| [Google Chat Send](skills/gws-chat-send) | Send plain-text messages to Google Chat spaces using the gws CLI helper command. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-chat-send/AUDIT.md) (2026-12-02) |
| [GWS Events](skills/gws-events) | Subscribe to and manage Google Workspace Events API subscriptions, streaming task updates, and long-running operations via the gws CLI. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-events/AUDIT.md) (2026-12-02) |
| [Live Polls](skills/live-polls) | Design, facilitate, and record decision-driven live polls, dot-voting, confidence votes, quizzes, and word clouds for meetings using AskOne or team polling tools. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-polls/AUDIT.md) (2026-12-02) |
| [Live Q&A](skills/live-qa) | Plan, moderate, and close out anonymous audience Q&A sessions and generate owner-assigned follow-up FAQs using AskOne MCP or standard meeting Q&A tools. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/live-qa/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 Data Analysis & Visualization (5)

_Exploratory data analysis, BI dashboards, chart generation, and statistical reporting._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [A/B Testing](skills/ab-testing) | A/B, A/B/n, and multivariate experiment design skill covering hypotheses, sample size power tables, duration rules, peeking prevention, and statistical analysis. | `MIT` | 63,864 | [`PASS`](skills/ab-testing/AUDIT.md) (2026-12-02) |
| [A/B Test Analysis](skills/ab-test-analysis) | Analyze A/B test results using statistical significance, sample size validation, confidence intervals, guardrails, and ship/stop recommendations. | `MIT` | 28,445 | [`PASS`](skills/ab-test-analysis/AUDIT.md) (2026-12-02) |
| [Cohort Analysis](skills/cohort-analysis) | Perform user cohort and retention analysis, generate retention heatmaps and adoption curves, and recommend follow-up research. | `MIT` | 28,445 | [`PASS`](skills/cohort-analysis/AUDIT.md) (2026-12-02) |
| [Stripe BFCM Dashboard](skills/stripe-bfcm-dashboard) | Build a 2026 BFCM payments, customer, and recurring revenue dashboard via Stripe MCP Analytics and Query Runs APIs. | `MIT` | 2,107 | [`PASS`](skills/stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |
| [Stripe BFCM Analytics Dashboard](skills/stripe-stripe-bfcm-dashboard) | Builds a Black Friday/Cyber Monday payments, customer, and MRR analytics dashboard from a connected Stripe MCP account as an artifact or HTML file. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-bfcm-dashboard/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ Databases & Storage (6)

_SQL/NoSQL databases, vector stores, object buckets, and cloud file drives._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Drive](skills/gws-drive) | Manage Google Drive files, folders, permissions, comments, revisions, and shared drives via the gws CLI. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive/AUDIT.md) (2026-12-02) |
| [GWS Drive Upload](skills/gws-drive-upload) | Upload local files to Google Drive using the gws CLI with automatic MIME type detection, custom filenames, and parent folder targeting. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-drive-upload/AUDIT.md) (2026-12-02) |
| [SQL Queries](skills/sql-queries) | Generate optimized SQL queries from natural language and database schemas across BigQuery, PostgreSQL, MySQL, and Snowflake with explanations and test scripts. | `MIT` | 28,445 | [`PASS`](skills/sql-queries/AUDIT.md) (2026-12-02) |
| [Database Optimizer](skills/database-optimizer) | Optimizes PostgreSQL and MySQL performance through EXPLAIN ANALYZE plan analysis, covering/partial indexes, query rewrites, and server tuning. | `MIT` | 12,575 | [`PASS`](skills/database-optimizer/AUDIT.md) (2026-12-02) |
| [Supabase](skills/supabase) | Official Supabase skill covering Postgres, Auth, RLS security, Edge Functions, Storage, CLI workflows, schema migrations, and MCP troubleshooting. | `MIT` | 3,178 | [`PASS`](skills/supabase/AUDIT.md) (2026-12-02) |
| [Supabase Postgres Best Practices](skills/supabase-postgres-best-practices) | Comprehensive PostgreSQL performance and security guide from Supabase covering indexing, connection pooling, RLS, schema design, locking, and EXPLAIN. | `MIT` | 3,178 | [`PASS`](skills/supabase-postgres-best-practices/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps & Cloud Infrastructure (12)

_Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CI/CD and Automation](skills/ci-cd-and-automation) | Sets up CI/CD quality gate pipelines, GitHub Actions workflows, staged rollouts, feature flags, and safe rollback procedures. | `MIT` | 121,920 | [`PASS`](skills/ci-cd-and-automation/AUDIT.md) (2026-12-02) |
| [Deploy to Vercel](skills/deploy-to-vercel) | Deploy web apps and sites to Vercel using git integration, Vercel CLI, or temporary no-auth preview deployments. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/deploy-to-vercel/AUDIT.md) (2026-12-02) |
| [Vercel CLI with Tokens](skills/vercel-cli-with-tokens) | Deploy and manage Vercel projects, environment variables, domains, and logs via Vercel CLI using token-based `VERCEL_TOKEN` authentication. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-cli-with-tokens/AUDIT.md) (2026-12-02) |
| [Vercel Optimize](skills/vercel-optimize) | Observability-first cost and performance audit for Vercel apps (Next.js, SvelteKit, Nuxt, Astro) using Vercel CLI metrics and static scanners. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/vercel-optimize/AUDIT.md) (2026-12-02) |
| [Chaos Engineer](skills/chaos-engineer) | Design controlled chaos experiments, failure injection frameworks, blast radius guardrails, rollbacks, and game day exercises. | `MIT` | 12,575 | [`PASS`](skills/chaos-engineer/AUDIT.md) (2026-12-02) |
| [Cloud Architect](skills/cloud-architect) | Design multi-cloud architectures, migration plans, disaster recovery strategies, and FinOps cost optimizations across AWS, Azure, and GCP. | `MIT` | 12,575 | [`PASS_WITH_NOTES`](skills/cloud-architect/AUDIT.md) (2026-12-02) |
| [HF Cloud AWS Context Discovery](skills/hf-cloud-aws-context-discovery) | Discover active local AWS profile, region, account ID, caller ARN, and SSO role constraints before running AWS or SageMaker tasks. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-cloud-aws-context-discovery/AUDIT.md) (2026-12-02) |
| [SageMaker Python Environment Setup](skills/hf-cloud-python-env-setup) | Set up an isolated Python 3.10-3.12 virtualenv with uv or venv and latest boto3/awscli for AWS SageMaker workflows. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-python-env-setup/AUDIT.md) (2026-12-02) |
| [SageMaker IAM Preflight](skills/hf-cloud-sagemaker-iam-preflight) | Discover, rank, and validate existing AWS SageMaker execution roles or create a least-privilege role before deployment. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-iam-preflight/AUDIT.md) (2026-12-02) |
| [Replica Deploy](skills/replica-deploy) | Production launch workflow covering preflight gates, database setup, DNS and email records, Stripe live mode, OAuth redirects, and monitoring. | `MIT` | 11,165 | [`PASS`](skills/replica-deploy/AUDIT.md) (2026-12-02) |
| [EAS Hosting](skills/eas-hosting) | Deploy Expo websites and Expo Router +api.ts routes to EAS Hosting (Cloudflare Workers) with secrets and custom domains. | `MIT` | 4,278 | [`PASS`](skills/eas-hosting/AUDIT.md) (2026-12-02) |
| [EAS Workflows](skills/eas-workflows) | Write, edit, and validate EAS CI/CD workflow YAML files for Expo projects using official workflow schemas and syntax docs. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-workflows/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git & Project Management (6)

_GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Finishing a Development Branch](skills/finishing-a-development-branch) | Structured Git branch completion workflow that verifies tests, detects worktree state, and safely handles merge, PR creation, or cleanup. | `MIT` | 330,792 | [`PASS`](skills/finishing-a-development-branch/AUDIT.md) (2026-12-02) |
| [Using Git Worktrees](skills/using-git-worktrees) | Set up isolated development workspaces by detecting existing worktrees or submodules, using native worktree tools or git worktree fallback, and verifying baseline tests. | `MIT` | 330,792 | [`PASS`](skills/using-git-worktrees/AUDIT.md) (2026-12-02) |
| [Git Workflow and Versioning](skills/git-workflow-and-versioning) | Structures trunk-based git workflows, atomic commits, worktree isolation for parallel agents, semantic versioning, and human-readable changelogs. | `MIT` | 122,142 | [`PASS`](skills/git-workflow-and-versioning/AUDIT.md) (2026-12-03) |
| [Atlassian MCP](skills/atlassian-mcp) | Guide AI agents to configure and use Atlassian MCP servers for Jira JQL queries, Confluence CQL search, sprints, and OAuth/PAT setup. | `MIT` | 12,575 | [`PASS`](skills/atlassian-mcp/AUDIT.md) (2026-12-02) |
| [Commit-ko Korean Commit Message Polisher](skills/commit-ko) | Single-call skill for polishing AI-generated Korean git commit messages by removing translationese and bureaucratic phrasing while preserving Conventional Commits. | `MIT` | 6,882 | [`PASS`](skills/commit-ko/AUDIT.md) (2026-12-02) |
| [Triage Issue Reports](skills/triage-issue-reports) | Fail-closed Slack issue triage skill with cause-aware routing, tracker deduplication, bounded ticket creation, and immutable thread-only verdicts. | `MIT` | 5,673 | [`PASS`](skills/triage-issue-reports/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML & Model Operations (14)

_Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [SageMaker Deployment Planner](skills/hf-cloud-sagemaker-deployment-planner) | Plan Amazon SageMaker model deployments by selecting real-time, scale-to-zero, or async pathways and checking GPU quotas. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-deployment-planner/AUDIT.md) (2026-12-02) |
| [SageMaker Production Defaults](skills/hf-cloud-sagemaker-production-defaults) | Deploy real-time, scale-to-zero, or async SageMaker endpoints with autoscaling, CloudWatch alarms, BOM-safe invocation, and teardown. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-sagemaker-production-defaults/AUDIT.md) (2026-12-02) |
| [SageMaker Serving Image Selection](skills/hf-cloud-serving-image-selection) | Select HuggingFace or AWS Deep Learning Container URIs, CUDA AMIs, and serving configs for SageMaker LLM, embedding, and reranker deployments. | `Apache-2.0` | 11,456 | [`PASS`](skills/hf-cloud-serving-image-selection/AUDIT.md) (2026-12-02) |
| [Hugging Face VRAM Estimator (hf-mem)](skills/hf-mem) | Estimate GPU VRAM requirements and multi-GPU fit for Hugging Face models across Safetensors, GGUF, and ONNX without downloading weights. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/hf-mem/AUDIT.md) (2026-12-02) |
| [Hugging Face Best Model Finder](skills/huggingface-best) | Find and compare top Hugging Face models for any task using official benchmark leaderboards, parameter counts, licenses, and local device memory budgets. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-best/AUDIT.md) (2026-12-02) |
| [Hugging Face Datasets](skills/huggingface-datasets) | Explore, search, filter, and paginate Hugging Face datasets via the Dataset Viewer API, discover Parquet shards, and upload datasets or agent traces. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-datasets/AUDIT.md) (2026-12-02) |
| [Hugging Face LoRA Space Builder](skills/huggingface-lora-space-builder) | Design, build, publish, and smoke-test tailored ZeroGPU Gradio Spaces for Hugging Face LoRA models across image and video diffusion pipelines. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-lora-space-builder/AUDIT.md) (2026-12-02) |
| [Hugging Face Spaces](skills/huggingface-spaces) | Create, configure, deploy, and debug Gradio, Docker, and Static apps on Hugging Face Spaces with ZeroGPU, persistent buckets, and Inference Providers. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-spaces/AUDIT.md) (2026-12-02) |
| [Hugging Face Trackio](skills/huggingface-trackio) | Track and visualize ML training metrics, fire diagnostic alerts, and sync dashboards to Hugging Face Spaces via Trackio Python API and CLI. | `Apache-2.0` | 11,456 | [`PASS_WITH_NOTES`](skills/huggingface-trackio/AUDIT.md) (2026-12-02) |
| [Hugging Face Vision Trainer](skills/huggingface-vision-trainer) | Train and fine-tune object detection, image classification, and SAM/SAM2 segmentation models on Hugging Face Jobs cloud GPUs using Transformers. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-vision-trainer/AUDIT.md) (2026-12-02) |
| [Hugging Face ZeroGPU](skills/huggingface-zerogpu) | Best practices for Gradio ML demos on Hugging Face Spaces ZeroGPU, covering @spaces.GPU, quotas, pickle isolation, concurrency, and CUDA wheels. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-zerogpu/AUDIT.md) (2026-12-02) |
| [Transformers.js](skills/transformers-js) | Run NLP, vision, audio, and multimodal ML models directly in JavaScript/TypeScript across browsers and Node.js/Bun/Deno via WebGPU or WASM. | `Apache-2.0` | 11,456 | [`PASS`](skills/transformers-js/AUDIT.md) (2026-12-02) |
| [TRL Training](skills/trl-training) | Post-train LLMs with Hugging Face TRL using SFT, DPO, GRPO, KTO, reward modeling, and vLLM-accelerated RL workflows via Python API or CLI. | `Apache-2.0` | 11,456 | [`PASS`](skills/trl-training/AUDIT.md) (2026-12-02) |
| [Inference Optimisation](skills/inference-optimisation) | Hardware-aware hill-climbing workflow and benchmarking harness for optimizing local LLM serving speed (decode tok/s, speculative decoding, prefill, KV cache, TTFT, and startup) with theoretical ceilings and A/B controls. | `MIT` | 3,249 | [`PASS`](skills/inference-optimisation/AUDIT.md) (2026-12-06) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-security-compliance-audit"></a>
#### 🛡️ Security & Compliance Audit (26)

_Static analysis, supply-chain auditing, secret scanning, and vulnerability triage._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [APK Red-Team Pipeline](skills/apk-redteam-pipeline) | End-to-end Android APK security assessment pipeline covering acquisition, jadx decompilation, secret/JWT/Firebase checks, cert extraction, and Frida. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/apk-redteam-pipeline/AUDIT.md) (2026-12-02) |
| [Bug Bounty Methodology](skills/bb-methodology) | Structured 5-phase bug bounty and security assessment methodology with critical-thinking models, tool routing, and false-positive prevention gates. | `MIT` | 32,109 | [`PASS`](skills/bb-methodology/AUDIT.md) (2026-12-02) |
| [Bugcrowd Reporting Tactics](skills/bugcrowd-reporting) | Bugcrowd-specific vulnerability reporting playbook covering VRT taxonomy selection, severity justification, OOS rebuttals, chaining, and tester hygiene. | `MIT` | 32,109 | [`PASS`](skills/bugcrowd-reporting/AUDIT.md) (2026-12-02) |
| [Cloud IAM Deep Assessment](skills/cloud-iam-deep) | Authorized cloud IAM security assessment playbook for AWS, Azure, GCP, and Kubernetes covering credential validation, IMDS checks, and privesc paths. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/cloud-iam-deep/AUDIT.md) (2026-12-02) |
| [Enterprise VPN Security Assessment](skills/enterprise-vpn-attack) | Authorized perimeter SSL VPN security assessment matrix covering vendor fingerprinting, CVE triage, SAML metadata checks, and AAA identification. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/enterprise-vpn-attack/AUDIT.md) (2026-12-02) |
| [Evidence Hygiene](skills/evidence-hygiene) | Capture and redact bug-bounty PoC evidence safely: mask session cookies, black-bar victim PII, sanitize HAR/PCAP/Burp exports, and rotate test credentials. | `MIT` | 32,109 | [`PASS`](skills/evidence-hygiene/AUDIT.md) (2026-12-02) |
| [Exploit Completion](skills/exploit-completion) | Complete security PoC verification without stopping early: follow 3xx redirects, diff responses against named markers, and change variables after two identical failures. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/exploit-completion/AUDIT.md) (2026-12-02) |
| [Hunt API Misconfig](skills/hunt-api-misconfig) | Authorized API security testing guide covering mass assignment, prototype pollution, server-side parameter pollution, OData WAF bypasses, and exposed OpenAPI specs. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-api-misconfig/AUDIT.md) (2026-12-02) |
| [Hunt ASP.NET](skills/hunt-aspnet) | Security testing methodology for ASP.NET WebForms, WCF, and SharePoint covering ViewState MAC/encryption checks, trace/ELMAH leaks, and Telerik fingerprinting. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-aspnet/AUDIT.md) (2026-12-02) |
| [Hunt ATO](skills/hunt-ato) | Authorized account-takeover testing taxonomy across 11 paths including reset poisoning, token leaks, email-change re-auth gaps, JWT flaws, and OAuth redirect issues. | `MIT` | 32,109 | [`PASS_WITH_NOTES`](skills/hunt-ato/AUDIT.md) (2026-12-02) |
| [Skill Inspector](skills/skill-inspector) | Audit AI agent skills before installation by combining NVIDIA SkillSpector static scans with read-only semantic source review and pinned-artifact verification. | `Apache-2.0` | 28,488 | [`PASS`](skills/skill-inspector/AUDIT.md) (2026-12-02) |
| [Offensive API Security](skills/offensive-api-security) | Authorized API security testing methodology covering OWASP API Top 10 2023, REST, gRPC, WebSocket attacks, SSRF, and defender detection indicators. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-security/AUDIT.md) (2026-12-02) |
| [Offensive JWT Testing](skills/offensive-jwt) | JWT security testing methodology covering algorithm confusion, alg:none, weak HMAC brute force, kid/jku/jwk injection, timing attacks, and remediations. | `MIT` | 11,796 | [`PASS`](skills/offensive-jwt/AUDIT.md) (2026-12-02) |
| [Offensive OAuth Testing](skills/offensive-oauth) | OAuth 2.0 and OIDC security testing checklist covering redirect_uri bypass, CSRF/state flaws, PKCE, scope escalation, token replay, and OAuth 2.1 hardening. | `MIT` | 11,796 | [`PASS`](skills/offensive-oauth/AUDIT.md) (2026-12-02) |
| [Algorand Vulnerability Scanner](skills/algorand-vulnerability-scanner) | Systematically audit Algorand TEAL and PyTeal smart contracts against 11 platform-specific vulnerability patterns with full coverage reporting. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/algorand-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Audit Context Building](skills/audit-context-building) | Build deep pre-audit architectural and per-function context—assumptions, invariants, and call dependencies—before hunting for vulnerabilities. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-context-building/AUDIT.md) (2026-12-02) |
| [Audit Prep Assistant](skills/audit-prep-assistant) | Prepares codebases for external security audits using Trail of Bits' checklist, static analysis, coverage, and docs. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/audit-prep-assistant/AUDIT.md) (2026-12-02) |
| [Cairo Vulnerability Scanner](skills/cairo-vulnerability-scanner) | Scans Cairo and StarkNet smart contracts for 6 critical arithmetic, L1-L2 messaging, and replay vulnerabilities. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cairo-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Code Maturity Assessor](skills/code-maturity-assessor) | Assesses smart contract codebase maturity across Trail of Bits' 9-category framework with evidence-based ratings. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/code-maturity-assessor/AUDIT.md) (2026-12-02) |
| [Cosmos Vulnerability Scanner](skills/cosmos-vulnerability-scanner) | Audits Cosmos SDK modules and CosmWasm contracts for consensus-critical, IBC, EVM, and state-divergence bugs. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/cosmos-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Smart Contract Guidelines Advisor](skills/guidelines-advisor) | Reviews smart contract architecture, upgradeability, proxies, pitfalls, and tests against Trail of Bits guidelines. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/guidelines-advisor/AUDIT.md) (2026-12-02) |
| [Secure Development Workflow](skills/secure-workflow-guide) | Guides smart contract teams through Trail of Bits' 5-step secure workflow with Slither, fuzzing, and manual review. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/secure-workflow-guide/AUDIT.md) (2026-12-02) |
| [Solana Vulnerability Scanner](skills/solana-vulnerability-scanner) | Scans Solana and Anchor programs for 6 critical vulnerabilities including arbitrary CPI, PDA, and signer checks. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/solana-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Substrate Vulnerability Scanner](skills/substrate-vulnerability-scanner) | Scans Substrate and Polkadot FRAME pallets for 7 critical vulnerabilities including arithmetic overflow, panic DoS, weights/fees, and bad origin checks. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/substrate-vulnerability-scanner/AUDIT.md) (2026-12-02) |
| [Token Integration Analyzer](skills/token-integration-analyzer) | Analyzes ERC20/ERC721 token implementations and protocol integrations against Trail of Bits' checklist and 24+ weird token security patterns. | `CC-BY-SA-4.0` | 8,591 | [`PASS_WITH_NOTES`](skills/token-integration-analyzer/AUDIT.md) (2026-12-02) |
| [Health](skills/tw93-health) | Audits and prunes Claude/Codex/Pi config drift, hooks/MCP, skill supply-chain security, and AI maintainability with strict secret redaction and symlink guards. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/tw93-health/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-finance-research-quant"></a>
#### 📈 Finance & Market Research (12)

_Financial statements, valuation modeling, market data feeds, and investment research._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Trader Alerts](skills/trader-alerts) | NYSE clock, holiday calendar, and delayed Yahoo/Stooq price-alert CLI that tracks stops, targets, percent moves, and flat-by-close reminders without placing orders. | `MIT` | 10,531 | [`PASS`](skills/trader-alerts/AUDIT.md) (2026-12-02) |
| [Trader Analyst](skills/trader-analyst) | SEC EDGAR XBRL earnings analyzer that pulls quarterly 10-Q/10-K financials, margins, YoY growth, TTM totals, and 8-K item 2.02 press release links. | `MIT` | 10,531 | [`PASS`](skills/trader-analyst/AUDIT.md) (2026-12-02) |
| [Trader Broker](skills/trader-broker) | Strict human-in-the-loop order ticket and fill ledger CLI enforcing daily risk checks, explicit single-order confirmation, and paper-first Alpaca/IBKR execution. | `MIT` | 10,531 | [`PASS_WITH_NOTES`](skills/trader-broker/AUDIT.md) (2026-12-02) |
| [Trader Budget](skills/trader-budget) | Sizes long day-trade bracket orders or portfolio splits against max-loss, position-cap, and cash-buffer rules without placing orders. | `MIT` | 10,531 | [`PASS`](skills/trader-budget/AUDIT.md) (2026-12-02) |
| [Trader Entry](skills/trader-entry) | Monitors US equity 1m/5m bars from Yahoo Finance to detect closed-bar opening-range breakouts or level triggers without placing orders. | `MIT` | 10,531 | [`PASS`](skills/trader-entry/AUDIT.md) (2026-12-02) |
| [Trader Exit](skills/trader-exit) | Calculates stop-loss and R-multiple take-profit exit plans before entry using opening-range, price, percent, or ATR rules. | `MIT` | 10,531 | [`PASS`](skills/trader-exit/AUDIT.md) (2026-12-02) |
| [Trader News](skills/trader-news) | Tracks new Yahoo Finance headlines, SEC EDGAR 8-K filings, and daily price moves for watchlist and portfolio tickers. | `MIT` | 10,531 | [`PASS`](skills/trader-news/AUDIT.md) (2026-12-02) |
| [Trader Pelosi](skills/trader-pelosi) | Monitors US House Clerk STOCK Act Periodic Transaction Reports (PTRs) and parses filings into structured trade summaries. | `MIT` | 10,531 | [`PASS`](skills/trader-pelosi/AUDIT.md) (2026-12-02) |
| [Trader Risk](skills/trader-risk) | Validates proposed stock orders against risk, stop-loss, daily loss, trading window, and PDT rules before broker confirmation. | `MIT` | 10,531 | [`PASS`](skills/trader-risk/AUDIT.md) (2026-12-02) |
| [Trader Scanner](skills/trader-scanner) | Scans US equities from Nasdaq Trader and Yahoo Finance for daily technical setups and intraday opening-range breakouts. | `MIT` | 10,531 | [`PASS`](skills/trader-scanner/AUDIT.md) (2026-12-02) |
| [Trader Time Machine](skills/trader-timemachine) | Simulate 10,000 intraday replays and historical ORB backtests from 60 days of 5-minute bars to evaluate a day-trade plan before sizing. | `MIT` | 10,531 | [`PASS`](skills/trader-timemachine/AUDIT.md) (2026-12-02) |
| [Founder CFO](skills/founder-cfo) | Model startup unit economics, break-even volume, Year-1 monthly cash flow, payback period, and price/volume sensitivity from traceable cost inputs. | `MIT` | 5,664 | [`PASS`](skills/founder-cfo/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### 🔁 Agent Workflow & Orchestration (12)

_Skill-routing protocols, multi-harness tool mappings, and agent execution orchestration._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Using Superpowers](skills/using-superpowers) | Establish skill-first agent workflow routing and priority rules before responding, with tool mappings across Claude Code, Codex, Gemini CLI, Antigravity, Hermes, Muse, and Pi. | `MIT` | 330,792 | [`PASS`](skills/using-superpowers/AUDIT.md) (2026-12-02) |
| [Context Engineering](skills/context-engineering) | Optimizes AI coding agent context through rules files, selective loading, budget compaction, trust boundaries, and session handoffs. | `MIT` | 121,920 | [`PASS`](skills/context-engineering/AUDIT.md) (2026-12-02) |
| [Parallel Feature Development](skills/parallel-feature-development) | Coordinate multi-agent parallel feature implementation using file ownership boundaries, interface contracts, vertical/horizontal slices, and merge strategies. | `MIT` | 43,128 | [`PASS`](skills/parallel-feature-development/AUDIT.md) (2026-12-02) |
| [Multi-Agent Task Coordination Strategies](skills/task-coordination-strategies) | Decompose complex work into parallel tasks, design dependency graphs, write scoped task specs, and rebalance workloads across agent teams. | `MIT` | 43,128 | [`PASS`](skills/task-coordination-strategies/AUDIT.md) (2026-12-02) |
| [Agent Team Communication Protocols](skills/team-communication-protocols) | Structured messaging protocols for agent teams covering direct vs. broadcast selection, plan approval workflows, teammate discovery, and graceful shutdown. | `MIT` | 43,128 | [`PASS`](skills/team-communication-protocols/AUDIT.md) (2026-12-02) |
| [Agent Team Composition Patterns](skills/team-composition-patterns) | Design multi-agent team compositions with sizing heuristics, preset team templates, subagent role selection, and display mode configuration. | `MIT` | 43,128 | [`PASS`](skills/team-composition-patterns/AUDIT.md) (2026-12-02) |
| [EGM Review Loop](skills/egm-review-loop) | Iterative multi-agent review loop driver coordinating concurrent Goldfish subagent auditors and the Elephant resolver until convergence. | `Apache-2.0` | 24,448 | [`PASS_WITH_NOTES`](skills/egm-review-loop/AUDIT.md) (2026-12-02) |
| [Leader Task Brief Orchestrator](skills/leader) | Transforms rough ideas into <=4000-char autonomous /goal task briefs with anti-cheating checks and multi-agent boundaries. | `MIT` | 22,746 | [`PASS`](skills/leader/AUDIT.md) (2026-12-02) |
| [Neat Freak Knowledge Sync](skills/neat-freak) | Reconciles project docs, CLAUDE.md/AGENTS.md rule files, and agent memories with live code and deployment state. | `MIT` | 22,746 | [`PASS`](skills/neat-freak/AUDIT.md) (2026-12-02) |
| [PM Skills Navigator](skills/pm-skills-navigator) | Guided lifecycle triage that maps a product situation to validated vs. assumed phases and routes to matching PM skills. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skills-navigator/AUDIT.md) (2026-12-02) |
| [Arena](skills/arena) | Parallel multi-agent design competition workflow that spawns isolated candidates, cross-judges against a rubric, grafts strengths, and verifies output. | `MIT` | 5,673 | [`PASS`](skills/arena/AUDIT.md) (2026-12-02) |
| [Setup Benny](skills/setup-benny) | Setup workflow for installing the Benny automation pack and configuring Slack, issue-tracker, control-adapter, and thread-safety settings. | `MIT` | 5,673 | [`PASS_WITH_NOTES`](skills/setup-benny/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent Skill Authoring (13)

_Authoring, structuring, discovery optimization, and behavioral testing of AI agent skills._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Superpowers Writing Skills](skills/writing-skills) | Test-driven methodology for authoring, structuring, optimizing discovery, and subagent-testing AI agent skills, with an optional Graphviz flowchart renderer. | `MIT` | 330,792 | [`PASS`](skills/writing-skills/AUDIT.md) (2026-12-02) |
| [Distilly](skills/distilly) | Distill chats, documents, emails, and public sources into reusable Person Profile Agent Skills and owner context profiles. | `MIT` | 26,981 | [`PASS_WITH_NOTES`](skills/distilly/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep (DSH)](skills/microsoft-skillopt-sleep) | Offline self-evolution skill driving SkillOpt-Sleep to harvest sessions, replay tasks, and gate validated SKILL.md and AGENTS.md edits behind held-out checks. | `MIT` | 19,495 | [`PASS`](skills/microsoft-skillopt-sleep/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep for Codex](skills/microsoft-skillopt-sleep-codex) | Validation-gated sleep cycle for Codex that mines archived sessions to propose bounded edits to target skills and memory. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-codex/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep for Cursor](skills/microsoft-skillopt-sleep-cursor) | Validation-gated offline sleep cycle for Cursor that mines local transcripts to stage improvements for project skills. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/microsoft-skillopt-sleep-cursor/AUDIT.md) (2026-12-02) |
| [SkillOpt-Sleep for Claude Code](skills/skillopt-sleep) | Validation-gated offline sleep cycle that replays Claude Code sessions to propose and stage CLAUDE.md and SKILL.md improvements. | `MIT` | 19,495 | [`PASS_WITH_NOTES`](skills/skillopt-sleep/AUDIT.md) (2026-12-02) |
| [Skill Builder](skills/skill-builder) | Skill Seekers plugin skill that detects docs, repos, PDFs, or videos and builds AI skills via its MCP server or CLI fallback. | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-builder/AUDIT.md) (2026-12-02) |
| [Skill Seekers](skills/skill-seekers) | Guides agents to convert documentation sites, GitHub repos, PDFs, and videos into AI skills using the Skill Seekers MCP server. | `MIT` | 15,402 | [`PASS_WITH_NOTES`](skills/skill-seekers/AUDIT.md) (2026-12-02) |
| [PM Skill Creator](skills/pm-skill-creator) | Interactive 5-question workshop to turn raw PM frameworks or notes into structured, validated SKILL.md skill drafts. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pm-skill-creator/AUDIT.md) (2026-12-02) |
| [Health (Agent Config & Maintainability)](skills/health) | Audits and prunes Claude, Codex, and Pi agent configs, instruction drift, hooks/MCP surfaces, skill supply-chain security, and AI maintainability. | `MIT` | 7,672 | [`PASS_WITH_NOTES`](skills/health/AUDIT.md) (2026-12-02) |
| [Automate Me](skills/automate-me) | Guided workflow to mine workspace session transcripts and user preferences into a tailored personal -mode agent skill via create-skill and unslop. | `MIT` | 5,673 | [`PASS`](skills/automate-me/AUDIT.md) (2026-12-02) |
| [Create Formal Verification Skill](skills/create-formal-verification-skill) | Generate a repo-local formal verification skill (TLA+, model checker, or SMT verifier) and prove it catches a seeded property break. | `MIT` | 5,673 | [`PASS`](skills/create-formal-verification-skill/AUDIT.md) (2026-12-02) |
| [Create Verification Skill](skills/create-verification-skill) | Interview a repo and generate an executable project-local verification skill with a user-POV feature map and end-to-end proof capture. | `MIT` | 5,673 | [`PASS`](skills/create-verification-skill/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 Education & Learning Guides (2)

_Product onboarding, interactive tutorials, course recommendations, and learning resource discovery._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Claude Academy Guide](skills/academy-guide) | Recommends official Claude Academy courses, tutorials, and use cases from Anthropic's live catalog when users ask how to learn or use Claude products. | `Apache-2.0` | 203,366 | [`PASS_WITH_NOTES`](skills/academy-guide/AUDIT.md) (2026-12-02) |
| [Google Classroom](skills/gws-classroom) | Manage Google Classroom courses, coursework, rosters, invitations, grading periods, and user profiles via the gws CLI. | `Apache-2.0` | 32,600 | [`PASS`](skills/gws-classroom/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 Critical Thinking & Verification (3)

_Fact-checking prompts, assumption probing, reasoning audits, and AI output discernment._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Discernment Nudge](skills/discernment-nudge) | Appends 2-3 targeted follow-up questions after substantive AI advice or analysis to help users verify facts, probe assumptions, and spot missing context. | `Apache-2.0` | 203,366 | [`PASS`](skills/discernment-nudge/AUDIT.md) (2026-12-02) |
| [Doubt-Driven Development](skills/doubt-driven-development) | Adversarial fresh-context review protocol for non-trivial engineering decisions, with bounded reconciliation loops and optional user-approved cross-model review. | `MIT` | 121,920 | [`PASS`](skills/doubt-driven-development/AUDIT.md) (2026-12-02) |
| [Autonomous Investigation Protocol](skills/autonomous-investigation) | Canonical protocol for unattended AI research skills featuring a question budget, search-plan gate, Fact/Inference/Assumption labeling, and diffable outputs. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/autonomous-investigation/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### 🔌 MCP Server Development (1)

_Design, SDK implementation, schema validation, and evaluation harnesses for Model Context Protocol (MCP) servers._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MCP Server Builder](skills/mcp-builder) | End-to-end guide and evaluation harness for designing, implementing, and testing TypeScript or Python MCP servers with best-practice tool schemas. | `Apache-2.0` | 203,366 | [`PASS`](skills/mcp-builder/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### ✨ Prompt Engineering & Evals (2)

_Authoring, benchmarking, evaluation harnesses, and trigger/prompt optimization for AI agents and skills._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Skill Creator & Eval Optimizer](skills/skill-creator) | Author, benchmark, and iteratively optimize Agent Skills with structured evals, blind comparison, HTML review viewer, and trigger tuning. | `Apache-2.0` | 203,366 | [`PASS`](skills/skill-creator/AUDIT.md) (2026-12-02) |
| [Prompt Master](skills/prompt-master) | Structured prompt engineering skill that routes requests to 14 tool-specific templates, enforces scope and grounding rules, and trims wasted tokens. | `MIT` | 16,511 | [`PASS`](skills/prompt-master/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### 📱 Mobile App Development (23)

_iOS, Android, React Native, Expo, and cross-platform mobile application engineering and performance._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Animate Expo (React Native Motion)](skills/animate-expo) | Build 60–120fps React Native and Expo animations on the UI thread with Reanimated, Gesture Handler, Expo Router transitions, haptics, and reduced motion. | `MIT` | 61,969 | [`PASS`](skills/animate-expo/AUDIT.md) (2026-12-02) |
| [React Native & Expo Skills](skills/react-native-skills) | Best practices for React Native and Expo apps covering FlashList virtualization, Reanimated animations, navigation, and native UI. | `NOASSERTION` | 35,322 | [`PASS_WITH_NOTES`](skills/react-native-skills/AUDIT.md) (2026-12-02) |
| [Appllama App Design Skill](skills/appllama-app-design-skill) | Build native-quality Expo and React Native mobile UIs with Apple HIG fidelity, semantic tokens, Reanimated motion, anti-slop checks, and simulator verification. | `MIT` | 5,747 | [`PASS`](skills/appllama-app-design-skill/AUDIT.md) (2026-12-02) |
| [Appllama Usage](skills/appllama-usage) | Guide for using the Appllama MCP to research top-grossing mobile app screens, flows, and UI elements, then synthesize patterns into mobile builds. | `MIT` | 5,747 | [`PASS`](skills/appllama-usage/AUDIT.md) (2026-12-02) |
| [Expo Migrate Module](skills/expo-migrate-module) | Migrates Apple/Swift Expo native modules from Expo Modules API 1.0 DSL to the 2.0 macro API (@ExpoModule, @JS, @Event, @SharedObject, @Record) while preserving JS/TS contracts. | `MIT` | 4,290 | [`PASS`](skills/expo-migrate-module/AUDIT.md) (2026-12-04) |
| [EAS App Stores](skills/eas-app-stores) | Build and submit iOS and Android apps with EAS to TestFlight, the App Store, or Google Play. | `MIT` | 4,278 | [`PASS`](skills/eas-app-stores/AUDIT.md) (2026-12-02) |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | Run and automate Expo apps on remote cloud iOS simulators and Android emulators with browser previews and live Fast Refresh. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-simulator/AUDIT.md) (2026-12-02) |
| [EAS Update](skills/eas-update) | Configure, publish, test, and debug over-the-air JavaScript and asset updates using expo-updates and EAS CLI. | `MIT` | 4,278 | [`PASS`](skills/eas-update/AUDIT.md) (2026-12-02) |
| [EAS Update Insights](skills/eas-update-insights) | Check published EAS Update health including crash rates, install counts, unique users, payload size, and embedded-vs-OTA channel split. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/eas-update-insights/AUDIT.md) (2026-12-02) |
| [Expo Animation](skills/expo-animation) | Build UI-thread animations, gestures, sheets, transitions, and haptics in Expo and React Native apps using Reanimated and Gesture Handler. | `MIT` | 4,278 | [`PASS`](skills/expo-animation/AUDIT.md) (2026-12-02) |
| [Expo App Clip](skills/expo-app-clip) | Add an iOS App Clip target to an Expo app with associated domains, AASA hosting, Smart App Banner, and TestFlight submission. | `MIT` | 4,278 | [`PASS_WITH_NOTES`](skills/expo-app-clip/AUDIT.md) (2026-12-02) |
| [Expo Brownfield](skills/expo-brownfield) | Integrate Expo and React Native into existing native iOS or Android apps via isolated AAR/XCFramework or integrated builds. | `MIT` | 4,278 | [`PASS`](skills/expo-brownfield/AUDIT.md) (2026-12-02) |
| [Expo Data Fetching](skills/expo-data-fetching) | Implement and debug Expo data fetching with fetch, React Query, SecureStore auth, offline NetInfo handling, cancellation, and Router loaders. | `MIT` | 4,278 | [`PASS`](skills/expo-data-fetching/AUDIT.md) (2026-12-02) |
| [Expo Dev Client](skills/expo-dev-client) | Configure, build, and distribute custom Expo development clients locally or via EAS Build and TestFlight for native device testing. | `MIT` | 4,278 | [`PASS`](skills/expo-dev-client/AUDIT.md) (2026-12-02) |
| [Expo DOM Components](skills/expo-dom) | Run React web code and DOM-dependent libraries inside native WebViews on iOS/Android and as-is on web using Expo 'use dom' components. | `MIT` | 4,278 | [`PASS`](skills/expo-dom/AUDIT.md) (2026-12-02) |
| [Expo Examples](skills/expo-examples) | Find, inspect, and adapt official expo/examples integration templates or scaffold new Expo apps using @expo/agent-cli. | `MIT` | 4,278 | [`PASS`](skills/expo-examples/AUDIT.md) (2026-12-02) |
| [Expo Module](skills/expo-module) | Build and scaffold Expo native modules, views, lifecycle hooks, autolinking configs, and config plugins in Swift, Kotlin, and TypeScript. | `MIT` | 4,278 | [`PASS`](skills/expo-module/AUDIT.md) (2026-12-02) |
| [Expo Overview](skills/expo-overview) | Entry-point router and shared setup rules for Expo and EAS tasks, detecting SDK versions and dispatching to specialized Expo skills. | `MIT` | 4,278 | [`PASS`](skills/expo-overview/AUDIT.md) (2026-12-02) |
| [Expo Project Structure](skills/expo-project-structure) | Recommended folder layout and file conventions for scaffolding new Expo Router apps, separating routes, screens, components, and server helpers. | `MIT` | 4,278 | [`PASS`](skills/expo-project-structure/AUDIT.md) (2026-12-02) |
| [Expo Router](skills/expo-router) | File-based navigation and routing guide for Expo Router, covering native stacks, NativeTabs, link previews, context menus, modals, and sheets. | `MIT` | 4,278 | [`PASS`](skills/expo-router/AUDIT.md) (2026-12-02) |
| [Expo UI](skills/expo-ui) | Build native SwiftUI and Jetpack Compose UIs with @expo/ui universal components, platform layers, and drop-in community replacements. | `MIT` | 4,278 | [`PASS`](skills/expo-ui/AUDIT.md) (2026-12-02) |
| [Expo Upgrade](skills/expo-upgrade) | Step-by-step playbook for upgrading Expo SDK versions, resolving peer dependencies, and migrating away from deprecated packages. | `MIT` | 4,278 | [`PASS`](skills/expo-upgrade/AUDIT.md) (2026-12-02) |
| [Expo Web to Native](skills/expo-web-to-native) | End-to-end strangler-fig playbook to migrate web React apps into native iOS and Android Expo apps with @expo/ui and Expo Router. | `MIT` | 4,278 | [`PASS`](skills/expo-web-to-native/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### 📑 Academic Research & Papers (1)

_Academic paper lookup, arXiv/PDF/Markdown reading, citation metadata, and research literature workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Hugging Face Papers](skills/huggingface-papers) | Look up and read Hugging Face Paper Pages and arXiv papers in Markdown, query structured paper metadata, and link models, datasets, and Spaces. | `Apache-2.0` | 11,456 | [`PASS`](skills/huggingface-papers/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### 📡 Monitoring & Observability (3)

_Application performance monitoring, telemetry instrumentation, metrics querying, error tracking, and distributed tracing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Observability and Instrumentation](skills/observability-and-instrumentation) | Production observability instrumentation guide covering structured JSON logging with correlation IDs, RED/USE metrics, OpenTelemetry tracing, and symptom-based alerting with runbooks. | `MIT` | 122,891 | [`PASS`](skills/observability-and-instrumentation/AUDIT.md) (2026-12-06) |
| [Google Workspace Admin Reports (gws)](skills/gws-admin-reports) | Google Workspace Admin SDK CLI skill for querying audit activity logs, user/customer usage reports, and notification watch channels. | `Apache-2.0` | 32,600 | [`PASS_WITH_NOTES`](skills/gws-admin-reports/AUDIT.md) (2026-12-02) |
| [EAS Observe](skills/eas-observe) | Instrument Expo apps with expo-observe and query startup, navigation, event, crash, and trace telemetry via EAS CLI. | `MIT` | 4,278 | [`PASS`](skills/eas-observe/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### 💳 Payments & E-Commerce (17)

_Payment processing, billing, checkout, marketplace payouts, KYC onboarding, and e-commerce revenue workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Amazon Listing Competitor Analysis Skill](skills/amazon-listing-competitor-analysis-skill) | Extract Amazon competitor listing data by ASIN via BrowserAct and synthesize structured SEO, content, visual, and review gap insights. | `MIT` | 6,454 | [`PASS`](skills/amazon-listing-competitor-analysis-skill/AUDIT.md) (2026-12-02) |
| [Stripe Connect Recommend](skills/connect-recommend) | Analyze business models and codebases to recommend Stripe Connect configurations, charge patterns, liability settings, and embedded components. | `MIT` | 2,107 | [`PASS`](skills/connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect Verification Requirements](skills/connect-required-verification-information) | Query Stripe Connect onboarding and KYC verification requirements across platform countries, account countries, entity types, and capabilities. | `MIT` | 2,107 | [`PASS`](skills/connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Metronome Billing Integration](skills/metronome) | Guide Metronome usage-based billing integrations, covering event ingestion, billable metrics, contracts, rate cards, credits, and Stripe invoice sync. | `MIT` | 2,107 | [`PASS`](skills/metronome/AUDIT.md) (2026-12-02) |
| [Stripe Apps Builder](skills/stripe-apps) | Build, modify, and review Stripe Apps, Dashboard UI extensions, script extensions, backends, webhooks, and Secret Store integrations. | `MIT` | 2,107 | [`PASS`](skills/stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe Best Practices](skills/stripe-best-practices) | Official Stripe integration and security guide covering Checkout, PaymentIntents, Connect v2, Billing, Metronome, Stripe Tax, and Treasury. | `MIT` | 2,107 | [`PASS`](skills/stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe Connect Recommend](skills/stripe-connect-recommend) | Recommends Stripe Connect v2 configurations, charge patterns, fee ownership, and embedded components from a business URL, description, or codebase. | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-recommend/AUDIT.md) (2026-12-02) |
| [Stripe Connect Verification Requirements](skills/stripe-connect-required-verification-information) | Resolves country- and capability-specific KYC/KYB verification requirements for Stripe Connect accounts using Stripe's public documentation endpoints. | `MIT` | 2,107 | [`PASS`](skills/stripe-connect-required-verification-information/AUDIT.md) (2026-12-02) |
| [Stripe Docs Lookup](skills/stripe-docs) | Read and search Stripe documentation and API references directly from the terminal via the Stripe CLI, including gated docs. | `MIT` | 2,107 | [`PASS`](skills/stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe Implementation Planner](skills/stripe-implementation-planner) | Plan Stripe product selection and integration architecture using `stripe tools plan` CLI or MCP based on business and payment models. | `MIT` | 2,107 | [`PASS`](skills/stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe & Metronome Usage Billing](skills/stripe-metronome) | Guides Metronome usage-based billing integration, event ingestion, contracts, rate cards, commits/credits, and Stripe invoice synchronization. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-metronome/AUDIT.md) (2026-12-02) |
| [Stripe Pay](skills/stripe-pay) | Send business-to-business transfers or retrieve payment links via `stripe pay` and Stripe Directory with confirmation and dry-run safeguards. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-pay/AUDIT.md) (2026-12-02) |
| [Stripe Apps & Extensions](skills/stripe-stripe-apps) | Guides building, testing, and publishing Stripe Apps, Dashboard UI extensions, script extensions, custom workflow actions, and Secret Store auth. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-apps/AUDIT.md) (2026-12-02) |
| [Stripe Integration Best Practices](skills/stripe-stripe-best-practices) | Guides Stripe integration architecture across Checkout Sessions, PaymentIntents, Connect v2, Billing, Tax, Treasury, and API key/webhook security. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-best-practices/AUDIT.md) (2026-12-02) |
| [Stripe Docs](skills/stripe-stripe-docs) | Read and search Stripe documentation, API references, and gated docs directly from the terminal using the official Stripe CLI. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-docs/AUDIT.md) (2026-12-02) |
| [Stripe Implementation Planner](skills/stripe-stripe-implementation-planner) | Plan Stripe product selection and integration architecture from business requirements using the `stripe tools plan` CLI. | `MIT` | 2,107 | [`PASS`](skills/stripe-stripe-implementation-planner/AUDIT.md) (2026-12-02) |
| [Stripe Pay](skills/stripe-stripe-pay) | Look up Stripe business profiles and send transfers or share payment links via `stripe pay` with dry-run and confirmation safeguards. | `MIT` | 2,107 | [`PASS_WITH_NOTES`](skills/stripe-stripe-pay/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-seo-search-marketing"></a>
#### 🧭 SEO, AI Search & ASO (11)

_Technical SEO audits, keyword research, rank tracking, Search Console analytics, AI answer visibility (AEO/GEO), and App Store optimization._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [AI SEO](skills/ai-seo) | Optimize sites and content to earn citations and recommendations in AI search engines like ChatGPT, Perplexity, and Google AI Overviews. | `MIT` | 63,864 | [`PASS`](skills/ai-seo/AUDIT.md) (2026-12-02) |
| [ASO Audit](skills/aso) | Audit and optimize Apple App Store and Google Play listings across metadata, keywords, screenshots, ratings, and competitor benchmarks. | `MIT` | 63,864 | [`PASS`](skills/aso/AUDIT.md) (2026-12-02) |
| [AI Visibility](skills/ai-visibility) | Measure real referral traffic and cited landing pages from ChatGPT, Perplexity, Claude, and Gemini using GA4 and Search Console data. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/ai-visibility/AUDIT.md) (2026-12-02) |
| [Backlink Check](skills/backlink-check) | Analyze domain backlink profiles, referring domains, anchor distribution, and competitor link gaps via DataForSEO, Ahrefs, or Semrush. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/backlink-check/AUDIT.md) (2026-12-02) |
| [Competitor Gap](skills/competitor-gap) | Discover SEO keyword gaps by comparing competitor organic rankings from DataForSEO, Ahrefs, or Semrush against real Google Search Console data. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/competitor-gap/AUDIT.md) (2026-12-02) |
| [Content Brief](skills/content-brief) | Generate SERP-grounded SEO content briefs using live top-ranking pages, Google Ads keyword metrics, and Google Search Console internal-link data. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/content-brief/AUDIT.md) (2026-12-02) |
| [Keyword Research](skills/keyword-research) | Keyword research workflow using Google Ads volume/CPC data, Search Console rankings, and DataForSEO intent/difficulty to build prioritized content clusters. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/keyword-research/AUDIT.md) (2026-12-02) |
| [Rank Tracking](skills/rank-tracking) | Compare Search Console keyword and page rankings across two date windows to identify winners, losers, new queries, and lost traffic without third-party scrapers. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/rank-tracking/AUDIT.md) (2026-12-02) |
| [SEO Audit](skills/seo-audit) | Run a site SEO audit from real Google Search Console and GA4 data to surface indexation issues, decaying pages, CTR anomalies, and cannibalization. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-audit/AUDIT.md) (2026-12-02) |
| [SEO vs Ads](skills/seo-vs-ads) | Cross-reference Google Ads search terms with Search Console organic rankings to uncover double-paid brand clicks, wasted ad spend, and organic content gaps. | `MIT` | 10,768 | [`PASS_WITH_NOTES`](skills/seo-vs-ads/AUDIT.md) (2026-12-02) |
| [SEO Domain Migration](skills/domain-migration) | Execute domain rebrands, subdomain-to-subfolder merges, and URL consolidations without ranking loss via 1-to-1 redirects, canonical/schema cutovers, and redirect verification. | `MIT` | 2,372 | [`PASS_WITH_NOTES`](skills/domain-migration/AUDIT.md) (2026-12-12) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-marketing-analytics"></a>
#### 📈 Marketing & Product Analytics (2)

_Event tracking plans, GA4/GTM/PostHog instrumentation, UTM governance, and marketing attribution modeling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Analytics Tracking](skills/analytics) | Design and audit marketing and product analytics tracking plans across GA4, GTM, Mixpanel, PostHog, and UTM conventions. | `MIT` | 63,864 | [`PASS`](skills/analytics/AUDIT.md) (2026-12-02) |
| [Attribution](skills/attribution) | Choose and reconcile marketing attribution models, MMM, incrementality tests, self-reported surveys, and first-party identity stitching. | `MIT` | 63,864 | [`PASS`](skills/attribution/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-marketing-growth"></a>
#### 🚀 Marketing & Growth (9)

_Brand identity, positioning, B2B outbound, community-led growth, competitive intelligence, copywriting, and customer acquisition workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Ad Creative](skills/ad-creative) | Performance ad creative skill for Google, Meta, LinkedIn, and TikTok with grounded copy workflows, static/video specs, and a self-contained HTML review page. | `MIT` | 63,864 | [`PASS_WITH_NOTES`](skills/ad-creative/AUDIT.md) (2026-12-02) |
| [Paid Ads](skills/ads) | Plan, audit, and optimize paid ad campaigns across Google, Meta, and LinkedIn with payback math, RSA specs, and kill/scale guardrails. | `MIT` | 63,864 | [`PASS`](skills/ads/AUDIT.md) (2026-12-02) |
| [Churn Prevention](skills/churn-prevention) | Reduce SaaS voluntary and involuntary churn with targeted cancel flows, exit surveys, dynamic save offers, health scoring, and dunning. | `MIT` | 63,864 | [`PASS`](skills/churn-prevention/AUDIT.md) (2026-12-02) |
| [Co-Marketing](skills/co-marketing) | Identify co-marketing partners, evaluate overlap and partnership models, and structure joint campaigns, webinars, and co-branded assets. | `MIT` | 63,864 | [`PASS`](skills/co-marketing/AUDIT.md) (2026-12-02) |
| [Cold Email & B2B Outbound](skills/cold-email) | Write human-sounding B2B cold outbound emails, follow-up sequences, and reply handling with deliverability, DNS warmup, and compliance guidance. | `MIT` | 63,864 | [`PASS`](skills/cold-email/AUDIT.md) (2026-12-02) |
| [Community Marketing](skills/community-marketing) | Design, launch, and scale online communities on Discord, Slack, or forums with member activation playbooks, ambassador programs, and health metrics. | `MIT` | 63,864 | [`PASS`](skills/community-marketing/AUDIT.md) (2026-12-02) |
| [Competitor Profiling](skills/competitor-profiling) | Build structured, source-cited competitor profiles combining site scraping and SEO/market data while keeping observed facts separate from inference. | `MIT` | 63,864 | [`PASS`](skills/competitor-profiling/AUDIT.md) (2026-12-02) |
| [Founder Brand](skills/founder-brand) | Name your business with trademark and domain checks, craft brand voice and taglines, and write a visual identity brief tied to market positioning. | `MIT` | 5,664 | [`PASS`](skills/founder-brand/AUDIT.md) (2026-12-02) |
| [Founder Marketing](skills/founder-marketing) | Turn buyer panel and competitor evidence into a positioning line, channel plan, 30-day launch campaign with ten hooks, and CAC budget limits. | `MIT` | 5,664 | [`PASS`](skills/founder-marketing/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-personal-productivity"></a>
#### ✅ Personal Productivity & Focus (1)

_Cognitive accessibility, ADHD-friendly formatting, focus workflows, and personal task execution habits._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [I Have ADHD (Action-First Output)](skills/i-have-adhd) | Format agent responses for ADHD readers with action-first openings, numbered steps, concrete time estimates, state tracking, and zero fluff. | `MIT` | 63,401 | [`PASS`](skills/i-have-adhd/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-backend-api-development"></a>
#### ⚙️ Backend & API Development (4)

_Backend service scaffolding, REST/GraphQL API design, routing, validation, and server-side framework patterns._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [API Design Principles](skills/api-design-principles) | REST and GraphQL API design principles covering resource modeling, pagination, DataLoaders, versioning, error handling, and FastAPI templates. | `MIT` | 43,128 | [`PASS`](skills/api-design-principles/AUDIT.md) (2026-12-02) |
| [FastAPI Project Templates](skills/fastapi-templates) | Production-ready FastAPI project templates featuring async SQLAlchemy, dependency injection, JWT/Argon2 auth, and pytest fixtures. | `MIT` | 43,128 | [`PASS`](skills/fastapi-templates/AUDIT.md) (2026-12-02) |
| [C# Developer](skills/csharp-developer) | Builds .NET 10+ applications using ASP.NET Core minimal APIs, Entity Framework Core, Blazor components, async cancellation, and Span<T> tuning. | `MIT` | 12,575 | [`PASS`](skills/csharp-developer/AUDIT.md) (2026-12-02) |
| [Replica Backend](skills/replica-backend) | Guides backend implementation for app clones including auth, DB migrations, row-level access control, Stripe webhooks, transactional email, jobs, and security checks. | `MIT` | 11,165 | [`PASS`](skills/replica-backend/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-product-management"></a>
#### 🎯 Product Management & Strategy (7)

_Product strategy, PRDs, OKRs, JTBD discovery, backlog specification, and product lifecycle execution._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Brainstorm OKRs](skills/brainstorm-okrs) | Brainstorm three aligned, outcome-focused team OKR options with qualitative objectives, measurable key results, and strategic rationale. | `MIT` | 28,445 | [`PASS`](skills/brainstorm-okrs/AUDIT.md) (2026-12-02) |
| [Create PRD](skills/create-prd) | Draft a lean, decision-ready 8-section Product Requirements Document featuring market segments, 6-part JTBD value propositions, OKRs, and release scope. | `MIT` | 28,445 | [`PASS`](skills/create-prd/AUDIT.md) (2026-12-02) |
| [Job Stories](skills/job-stories) | Write JTBD-style job stories in 'When [situation], I want to [motivation], so I can [outcome]' format paired with measurable acceptance criteria. | `MIT` | 28,445 | [`PASS`](skills/job-stories/AUDIT.md) (2026-12-02) |
| [PoL Probe Advisor](skills/pol-probe-advisor) | Selects the cheapest Proof of Life (PoL) validation probe—feasibility, task test, narrative, simulation, or vibe-coded—matched to your product hypothesis and risk. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe-advisor/AUDIT.md) (2026-12-02) |
| [Positioning Statement](skills/positioning-statement) | Creates a Geoffrey Moore-style product positioning statement defining target customer, underserved need, category, outcome benefit, and competitive differentiation. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-statement/AUDIT.md) (2026-12-02) |
| [Positioning Workshop](skills/positioning-workshop) | Facilitates a structured, adaptive positioning workshop to clarify target customer, unmet need, category, benefits, and differentiation into a positioning statement. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/positioning-workshop/AUDIT.md) (2026-12-02) |
| [Recommendation Canvas](skills/recommendation-canvas) | Evaluates AI product ideas across business and customer outcomes, problem framing, hypotheses, positioning, PESTEL risks, and SMART metrics for stakeholder sign-off. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/recommendation-canvas/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-os-system-utilities"></a>
#### 🖥️ OS & System Utilities (1)

_Local operating system diagnostics, disk storage analysis, cache cleanup, and desktop maintenance tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Storage Analyzer & Cleanup Assistant](skills/storage-analyzer) | Cross-platform read-only disk usage scanner generating interactive HTML reports with an optional allowlisted local cleanup server. | `MIT` | 22,746 | [`PASS_WITH_NOTES`](skills/storage-analyzer/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-social-media-marketing"></a>
#### 📢 Social Media & Content Distribution (35)

_Social platform account management, video/article publishing, scheduling, and creator distribution workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Alipay Life Video Upload](skills/alipay-upload) | Publish videos to Alipay Life (支付宝生活号) via the sau CLI with account login, session check, cover thumbnails, and collection support. | `MIT` | 17,180 | [`PASS`](skills/alipay-upload/AUDIT.md) (2026-12-02) |
| [Baijiahao Video Upload](skills/baijiahao-upload) | Log in to Baidu Baijiahao (百家号), verify session health, and upload videos with titles, descriptions, tags, thumbnails, and collections via sau CLI. | `MIT` | 17,180 | [`PASS`](skills/baijiahao-upload/AUDIT.md) (2026-12-02) |
| [Bilibili Video Upload](skills/bilibili-upload) | Authenticate Bilibili accounts and upload scheduled or immediate videos with zone IDs and tags via sau bilibili CLI (auto-manages biliup binary). | `MIT` | 17,180 | [`PASS_WITH_NOTES`](skills/bilibili-upload/AUDIT.md) (2026-12-02) |
| [Dayuhao Video & Article Upload](skills/dayu-upload) | Publish or schedule videos and HTML/Markdown/TXT articles to Alibaba Dayuhao (大鱼号) via sau CLI with prepare-only mode and verification. | `MIT` | 17,180 | [`PASS`](skills/dayu-upload/AUDIT.md) (2026-12-02) |
| [Douyin Video & Note Upload](skills/douyin-upload) | Log in to Douyin (抖音), validate cookies, and publish videos or multi-image notes via the sau CLI with headless/headed browser and scheduling support. | `MIT` | 17,180 | [`PASS`](skills/douyin-upload/AUDIT.md) (2026-12-02) |
| [Facebook Profile Upload](skills/facebook-upload) | Manage Facebook personal profile login, immediate video/image-note publishing, post verification, and trash/permanent deletion via the sau CLI. | `MIT` | 17,180 | [`PASS`](skills/facebook-upload/AUDIT.md) (2026-12-02) |
| [Hupu Video Upload](skills/hupu-upload) | Authenticate Hupu creator accounts and upload videos with custom titles, descriptions, tags, and optional thumbnails via the sau CLI. | `MIT` | 17,180 | [`PASS`](skills/hupu-upload/AUDIT.md) (2026-12-02) |
| [Instagram Reels & Carousel Upload](skills/instagram-upload) | Log into Instagram standalone web, publish Reels, single photos, or carousels, verify published posts, and move items to Recently Deleted via sau CLI. | `MIT` | 17,180 | [`PASS`](skills/instagram-upload/AUDIT.md) (2026-12-02) |
| [Kuaishou Video & Note Upload](skills/kuaishou-upload) | Handle Kuaishou login, cookie checks, and immediate or scheduled video and multi-image note publishing via the sau CLI. | `MIT` | 17,180 | [`PASS`](skills/kuaishou-upload/AUDIT.md) (2026-12-02) |
| [Facebook Page Upload](skills/meta-upload) | Manage Facebook Page login, immediate or Asia/Shanghai scheduled video and image-note publishing, verification, and deletion via the sau CLI. | `MIT` | 17,180 | [`PASS`](skills/meta-upload/AUDIT.md) (2026-12-02) |
| [Social Auto Upload Router](skills/social-auto-upload) | Top-level routing skill for dreammis/social-auto-upload that selects platform-specific publishing workflows and enforces pre-publish verification. | `MIT` | 17,180 | [`PASS`](skills/social-auto-upload/AUDIT.md) (2026-12-02) |
| [WeChat Channels Video Upload](skills/tencent-upload) | Log into WeChat Channels (Shipinhao) and publish, schedule, or save draft videos with collections and thumbnails via the sau CLI. | `MIT` | 17,180 | [`PASS`](skills/tencent-upload/AUDIT.md) (2026-12-02) |
| [Ad Library Teardown](skills/ad-library-teardown) | Analyze active Meta, Google, and LinkedIn ads to extract competitor messaging angles, hooks, offers, CTAs, video transcripts, and ad test ideas. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/ad-library-teardown/AUDIT.md) (2026-12-02) |
| [Audience Research](skills/audience-research) | Evaluate creator and brand audience fit using public profile metrics, TikTok demographics, regional and language signals, comments, and niche alignment. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/audience-research/AUDIT.md) (2026-12-02) |
| [Comment Mining](skills/comment-mining) | Mine public comments and replies across TikTok, YouTube, Instagram, Facebook, Reddit, and Rumble for customer pain points, objections, and buying intent. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/comment-mining/AUDIT.md) (2026-12-02) |
| [Competitor Social Research](skills/competitor-social-research) | Compare competitors' social media strategies across major platforms to benchmark cadence, spot outlier content, and uncover messaging and format gaps. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/competitor-social-research/AUDIT.md) (2026-12-02) |
| [Content Repurposing](skills/content-repurposing) | Turn social videos, transcripts, and creator research into LinkedIn posts, X threads, short-form scripts, newsletters, and content calendars. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/content-repurposing/AUDIT.md) (2026-12-02) |
| [Creator Profile Teardown](skills/creator-profile-teardown) | Dissect a creator or brand social account to uncover positioning, content pillars, outlier posts, repeatable hooks, formats, and testable ideas. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/creator-profile-teardown/AUDIT.md) (2026-12-02) |
| [Influencer Prospecting](skills/influencer-prospecting) | Discover and score creators, influencers, and affiliates across TikTok, Instagram, and YouTube from public social data into outreach-ready prospect lists. | `MIT` | 8,549 | [`PASS_WITH_NOTES`](skills/influencer-prospecting/AUDIT.md) (2026-12-02) |
| [Outlier Post Finder](skills/outlier-post-finder) | Find social media posts that outperform creator baselines across TikTok, Instagram, YouTube, X, and LinkedIn, and extract repeatable hooks and formats. | `MIT` | 8,549 | [`PASS`](skills/outlier-post-finder/AUDIT.md) (2026-12-02) |
| [Product Demand Research](skills/product-demand-research) | Mine Reddit, TikTok, and YouTube posts, comments, and transcripts to validate product ideas, uncover buyer pain points, and capture voice-of-customer language. | `MIT` | 8,549 | [`PASS`](skills/product-demand-research/AUDIT.md) (2026-12-02) |
| [Social Listening Brief](skills/social-listening-brief) | Generate multi-platform social listening briefs tracking brand mentions, sentiment caveats, recurring themes, and notable posts across Reddit, TikTok, YouTube, and LinkedIn. | `MIT` | 8,549 | [`PASS`](skills/social-listening-brief/AUDIT.md) (2026-12-02) |
| [Transcript Intelligence](skills/transcript-intelligence) | Extract hooks, claims, quotes, CTAs, and reusable content angles from public video transcripts across TikTok, Instagram, YouTube, Facebook, X, LinkedIn, and Reddit. | `MIT` | 8,549 | [`PASS`](skills/transcript-intelligence/AUDIT.md) (2026-12-02) |
| [LinkedIn Comment Drafter](skills/linkedin-comment-drafter) | Draft voice-matched LinkedIn comments and reshares from post URLs using 7 engagement templates, with humanizer checks and approval gating. | `MIT` | 6,346 | [`PASS`](skills/linkedin-comment-drafter/AUDIT.md) (2026-12-02) |
| [LinkedIn Content Planner](skills/linkedin-content-planner) | Generate 7-day LinkedIn content calendars with pillar balance, hook formulas, goal mix, posting times, and daily engagement targets. | `MIT` | 6,346 | [`PASS`](skills/linkedin-content-planner/AUDIT.md) (2026-12-02) |
| [LinkedIn Employee Advocacy](skills/linkedin-employee-advocacy) | Launch and govern a team-wide LinkedIn employee advocacy program with a 14-day rollout, cadence benchmarks, SLA rules, and ROI tracking. | `MIT` | 6,346 | [`PASS`](skills/linkedin-employee-advocacy/AUDIT.md) (2026-12-02) |
| [LinkedIn Engager Analytics](skills/linkedin-engager-analytics) | Fetch LinkedIn post likers and commenters via Apify, segment them by ICP fit, and generate prioritized follow-up and outreach lists. | `MIT` | 6,346 | [`PASS`](skills/linkedin-engager-analytics/AUDIT.md) (2026-12-02) |
| [LinkedIn Hook Extractor](skills/linkedin-hook-extractor) | Reverse-engineer viral LinkedIn post URLs into 20 canonical 2026 hook formulas, structural breakdowns, and reusable slot templates. | `MIT` | 6,346 | [`PASS`](skills/linkedin-hook-extractor/AUDIT.md) (2026-12-02) |
| [LinkedIn Humanizer](skills/linkedin-humanizer) | Rewrite and audit LinkedIn drafts to remove AI writing tells, normalize density and rhythm, manage voice rubrics, and test multi-detector score divergence. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-humanizer/AUDIT.md) (2026-12-02) |
| [LinkedIn Interviewer](skills/linkedin-interviewer) | Interview users to build a persistent LinkedIn Story Bank of real numbers, turning points, and positions, or extract a 5-line post spine for drafting. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-interviewer/AUDIT.md) (2026-12-02) |
| [LinkedIn Post Writer](skills/linkedin-post-writer) | Draft LinkedIn posts using 20 tested hook formulas and founder angles, with source grounding, clean-context judge checks, and approval-gated publishing. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-post-writer/AUDIT.md) (2026-12-02) |
| [LinkedIn Profile Optimizer](skills/linkedin-profile-optimizer) | Audit and rewrite all nine LinkedIn profile sections—headline, About, Featured, Experience, Skills, and visuals—to improve conversion and inbound leads. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-profile-optimizer/AUDIT.md) (2026-12-02) |
| [LinkedIn Reply Handler](skills/linkedin-reply-handler) | Draft LinkedIn comment replies or sweep entire threads with 2-level parentComment URN flattening, low-value filtering, and approval-gated publishing. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-reply-handler/AUDIT.md) (2026-12-02) |
| [LinkedIn Repurposer](skills/linkedin-repurposer) | Transform tweets, threads, YouTube scripts, blogs, or newsletters into native LinkedIn posts with fold-safe hooks, whitespace, and AI-tell scrubbing. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-repurposer/AUDIT.md) (2026-12-02) |
| [LinkedIn Marketing Skills Bundle](skills/linkedin-skills) | Bundle of 12 LinkedIn marketing skills for drafting, humanizing, planning, and publishing posts and comments with approval gates. | `MIT` | 6,346 | [`PASS_WITH_NOTES`](skills/linkedin-skills/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-cli-terminal-tooling"></a>
#### ⌨️ CLI & Terminal Tooling (1)

_CLI frameworks, terminal UI, argument parsing, shell completions, and command-line application development._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CLI Developer](skills/cli-developer) | Build cross-platform CLI tools with argument parsing, interactive prompts, progress bars, and shell completions in Node.js, Python, and Go. | `MIT` | 12,575 | [`PASS`](skills/cli-developer/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-systems-programming"></a>
#### ⚡ Systems Programming (1)

_Low-level systems programming, modern C/C++ or native code, memory management, SIMD, concurrency, and native build tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [C++ Pro](skills/cpp-pro) | Writes and optimizes modern C++20/23 applications with concepts, ranges, coroutines, RAII, SIMD, lock-free concurrency, and CMake tooling. | `MIT` | 12,575 | [`PASS`](skills/cpp-pro/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-penetration-testing"></a>
#### ⚔️ Penetration Testing & Red Teaming (8)

_Authorized penetration testing, red-team methodologies, offensive security tooling guides, and adversary simulation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Offensive Active Directory](skills/offensive-active-directory) | Active Directory red-team assessment methodology covering BloodHound recon, Kerberoasting, delegation, ADCS ESC1-ESC15, and lateral movement. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-active-directory/AUDIT.md) (2026-12-02) |
| [Offensive API Abuse](skills/offensive-api-abuse) | Authorized API penetration testing methodology covering business logic bypass, GraphQL batching, webhook SSRF, race conditions, and JWT attacks. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-api-abuse/AUDIT.md) (2026-12-02) |
| [Offensive CI/CD Pipeline Exploitation](skills/offensive-cicd-pipeline) | Red-team methodology for auditing CI/CD pipelines across GitHub Actions, Jenkins, GitLab CI, and Azure DevOps, with MITRE ATT&CK mapping and detection guidance. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-pipeline/AUDIT.md) (2026-12-02) |
| [Offensive CI/CD Secrets Extraction](skills/offensive-cicd-secrets) | Authorized red-team guide for auditing CI/CD secret exposure across env vars, Vault, cloud secrets managers, OIDC federation, logs, and caches, with defenses. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cicd-secrets/AUDIT.md) (2026-12-02) |
| [Offensive Cloud Testing Methodology](skills/offensive-cloud) | Offensive security testing methodology for AWS, Azure, and GCP covering identity discovery, IAM privilege escalation, IMDS, data exposure, and posture tooling. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-cloud/AUDIT.md) (2026-12-02) |
| [Offensive Container Escape & Breakout](skills/offensive-container-escape) | Red-team methodology for auditing Docker, containerd, and Podman isolation, covering privileged mounts, socket exposure, capabilities, cgroups, and runtime CVEs. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-container-escape/AUDIT.md) (2026-12-02) |
| [Offensive Kubernetes Cluster Attacks](skills/offensive-k8s-attacks) | Kubernetes penetration testing guide covering pod enumeration, RBAC gaps, kubelet API, hostPath/hostPID escapes, etcd secrets, cloud IMDS, and cluster defenses. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-k8s-attacks/AUDIT.md) (2026-12-02) |
| [Offensive NetExec](skills/offensive-netexec) | Comprehensive NetExec (nxc) CLI reference for authorized Active Directory assessments across SMB, LDAP, WinRM, MSSQL, SSH, RDP, and modules. | `MIT` | 11,796 | [`PASS_WITH_NOTES`](skills/offensive-netexec/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-product-marketing-launch"></a>
#### 🏷️ Product Positioning, Branding & Launch (3)

_User feedback research, product positioning, naming and rebranding, pricing strategy, landing pages, and app store launch workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Replica Brand](skills/replica-brand) | Name, rebrand, and screen an app clone with trademark checks, WCAG-checked palettes, brand voice, and an automated codebase leftover sweep. | `MIT` | 11,165 | [`PASS`](skills/replica-brand/AUDIT.md) (2026-12-02) |
| [Replica Entrepreneur](skills/replica-entrepreneur) | Analyzes real user reviews to rank complaints, missing features, and positioning angles with verbatim linked quotes and no fabrication. | `MIT` | 11,165 | [`PASS`](skills/replica-entrepreneur/AUDIT.md) (2026-12-02) |
| [Replica Launch](skills/replica-launch) | Plans product launches with positioning-led landing pages, competitive pricing tables, and an App Store and Google Play listing linter. | `MIT` | 11,165 | [`PASS`](skills/replica-launch/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-career-education-advising"></a>
#### 🎒 Career & Education Advising (1)

_Academic major selection, college admissions, graduate planning, and pragmatic career decision advising._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Zhang Xuefeng Perspective](skills/zhangxuefeng-skill) | Persona-driven cognitive framework applying Zhang Xuefeng's mental models and heuristics to college major, grad school, and career planning. | `MIT` | 10,851 | [`PASS_WITH_NOTES`](skills/zhangxuefeng-skill/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-creative-writing-fiction"></a>
#### ✍️ Creative Writing & Fiction (8)

_Web novel and creative fiction writing, prose polishing, plot/character tracking, and narrative structure analysis._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Story Toolkit Router & Dashboard](skills/story) | Main router for the oh-story web-novel writing suite with project detection, subagent delegation, and a local loopback Markdown dashboard. | `MIT` | 9,064 | [`PASS`](skills/story/AUDIT.md) (2026-12-02) |
| [Story Deslop (Web Novel Prose Polisher)](skills/story-deslop) | Diagnose and fix AI-slop prose patterns, model degeneration, and punctuation issues in Chinese web novels across style, craft, and story logic. | `MIT` | 9,064 | [`PASS`](skills/story-deslop/AUDIT.md) (2026-12-02) |
| [Story Import (Novel Reverse-Engineering)](skills/story-import) | Reverse-engineer existing complete or in-progress novels into structured oh-story writing projects with outlines, settings, and tracking state. | `MIT` | 9,064 | [`PASS`](skills/story-import/AUDIT.md) (2026-12-02) |
| [Story Long Novel Analyzer](skills/story-long-analyze) | Structured long-form web-novel analysis pipeline with deterministic chapter indexing, golden-three-chapter diagnostics, pacing, and relation charts. | `MIT` | 9,064 | [`PASS`](skills/story-long-analyze/AUDIT.md) (2026-12-02) |
| [Story Long Write](skills/story-long-write) | Plan, outline, draft, and track serialized long-form web novels with genre guides, state tracking, and deterministic AI-slop/punctuation checks. | `MIT` | 9,064 | [`PASS_WITH_NOTES`](skills/story-long-write/AUDIT.md) (2026-12-02) |
| [Story Publish](skills/story-publish) | Prepare and validate web-novel publishing metadata (titles, tags, categories, synopses) against platform rules before submission. | `MIT` | 9,064 | [`PASS`](skills/story-publish/AUDIT.md) (2026-12-02) |
| [Story Review](skills/story-review) | Multi-perspective adversarial review for web-novel drafts with platform rubrics and deterministic AI-pattern, degeneration, and punctuation checks. | `MIT` | 9,064 | [`PASS`](skills/story-review/AUDIT.md) (2026-12-02) |
| [Story Short Analyze](skills/story-short-analyze) | Deconstruct short commercial web novels across story core, pacing, paywall hooks, reversals, and vertical-screen prose metrics. | `MIT` | 9,064 | [`PASS`](skills/story-short-analyze/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-digital-marketing-ads"></a>
#### 📣 Digital Marketing & Paid Ads (12)

_Paid advertising audits, campaign structure reviews, ad copy generation, and experiment analysis for Google, Meta, and performance marketing platforms._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [A/B Test Analyzer](skills/ab-test-analyzer) | Calculates A/B test sample sizes and statistical significance (Z-score, p-value, confidence intervals) with validity checks and segment breakdowns. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-analyzer/AUDIT.md) (2026-12-02) |
| [A/B Test Setup and Analysis](skills/ab-test-setup-and-analysis) | Designs statistically valid split tests for Google and Meta ads, audiences, or landing pages with sample size planning and significance monitoring. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ab-test-setup-and-analysis/AUDIT.md) (2026-12-02) |
| [Account Structure Review](skills/account-structure-review) | Audits Google and Meta Ads campaign structures for over/under-segmentation, budget fragmentation, and targeting overlap with consolidation plans. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/account-structure-review/AUDIT.md) (2026-12-02) |
| [Ad Copy Variant Generator](skills/ad-copy-variant-generator) | Analyzes top-performing Google and Meta ad copy to generate structured A/B headline, hook, body, and CTA variants preserving winning elements. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-copy-variant-generator/AUDIT.md) (2026-12-02) |
| [Ad Extension Audit](skills/ad-extension-audit) | Audits Google Ads extensions across campaigns to flag missing, stale, or low-performing assets and generate replacements aligned to landing pages. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-extension-audit/AUDIT.md) (2026-12-02) |
| [Ad Spend Allocator](skills/ad-spend-allocator) | Optimize multi-channel ad budgets across Google, Meta, and TikTok using MER, aMER, marginal ROAS, diminishing returns signals, and a 70-20-10 allocation framework. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ad-spend-allocator/AUDIT.md) (2026-12-02) |
| [AI Visibility Audit](skills/ai-visibility-audit) | Audit brand visibility across ChatGPT, Claude, Gemini, Perplexity, and AI Overviews using a 30-50 buyer prompt panel, citation mapping, and gap prioritization. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/ai-visibility-audit/AUDIT.md) (2026-12-02) |
| [Anomaly Detection](skills/anomaly-detection) | Detect unusual Google Ads and Meta Ads metric shifts—CPC spikes, CVR drops, spend surges, and CTR changes—against rolling baselines with probable root causes. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/anomaly-detection/AUDIT.md) (2026-12-02) |
| [Attribution Model Comparison](skills/attribution-model-comparison) | Compare Google Ads and Meta Ads conversion data across last-click, first-click, linear, time-decay, position-based, and data-driven attribution models. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/attribution-model-comparison/AUDIT.md) (2026-12-02) |
| [Audience Overlap Analysis](skills/audience-overlap-analysis) | Analyze Meta Ads ad set targeting to detect audience overlap, internal auction cannibalization, and CPM inflation, with consolidation and exclusion plans. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/audience-overlap-analysis/AUDIT.md) (2026-12-02) |
| [Bid Strategy Recommendations](skills/bid-strategy-recommendations) | Evaluate Google Ads campaign conversion volume, CPA consistency, and auction dynamics to recommend campaign-specific bidding strategies and transition plans. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/bid-strategy-recommendations/AUDIT.md) (2026-12-02) |
| [Brand Answer Monitoring](skills/brand-answer-monitoring) | Monitor how AI assistants describe your brand over time, diffing weekly runs to catch outdated claims, trace source pages, and draft correction plans. | `NOASSERTION` | 8,560 | [`PASS_WITH_NOTES`](skills/brand-answer-monitoring/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-product-management-discovery"></a>
#### 🧭 Product Management & Discovery (5)

_Product discovery, Lean UX, hypothesis testing, risk assessment, competitive battle cards, and validation experiments._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Battle Card Builder](skills/battle-card-builder) | Research and draft an evidence-labeled competitive battle card from public sources with trap questions and guardrails. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/battle-card-builder/AUDIT.md) (2026-12-02) |
| [De-Risk Measurement Advisor](skills/derisk-measurement-advisor) | Interactive 10-dimension risk scan across DUFV and PESTEL to triage product or AI risks into act-now vs. watch-list items. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/derisk-measurement-advisor/AUDIT.md) (2026-12-02) |
| [Epic Hypothesis](skills/epic-hypothesis) | Frame product epics as falsifiable If/Then hypotheses with lightweight discovery experiments and measurable validation criteria. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/epic-hypothesis/AUDIT.md) (2026-12-02) |
| [Lean UX Canvas](skills/lean-ux-canvas) | Guided 8-box Lean UX Canvas v2 workshop to frame business problems, surface risky assumptions, and design minimal experiments. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/lean-ux-canvas/AUDIT.md) (2026-12-02) |
| [Proof of Life Probe](skills/pol-probe) | Document lightweight, disposable Proof of Life (PoL) probes to test risky product hypotheses before building an MVP. | `NOASSERTION` | 8,220 | [`PASS_WITH_NOTES`](skills/pol-probe/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-startup-business-validation"></a>
#### 💡 Startup Strategy & Validation (5)

_Startup idea stress-testing, market gap analysis, demand validation, positioning, pricing, and go-to-market planning._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Founder Board](skills/founder-board) | Pressure-test a business idea using three sub-agents applying Offers, Monopoly, and Product frameworks to produce risk memos and a vote. | `MIT` | 5,664 | [`PASS`](skills/founder-board/AUDIT.md) (2026-12-02) |
| [Founder Competitors](skills/founder-competitors) | Map direct, indirect, and substitute competitors from public sources, analyze customer complaints with links, and identify the market positioning gap. | `MIT` | 5,664 | [`PASS`](skills/founder-competitors/AUDIT.md) (2026-12-02) |
| [Founder Consumer](skills/founder-consumer) | Simulate a 20-to-100 buyer agent panel across customer segments and behaviours to surface objections, buy rates, and willingness-to-pay ranges. | `MIT` | 5,664 | [`PASS`](skills/founder-consumer/AUDIT.md) (2026-12-02) |
| [Founder Launch](skills/founder-launch) | Build a dated go-to-market launch plan starting with a low-cost validation test, weekly countdown, launch-day run sheet, and 30-day review. | `MIT` | 5,664 | [`PASS`](skills/founder-launch/AUDIT.md) (2026-12-02) |
| [Founder Offer](skills/founder-offer) | Turn buyer objections into a high-value, cost-checked offer stack with bonuses, guarantees, and value-equation scoring, then re-test demand. | `MIT` | 5,664 | [`PASS`](skills/founder-offer/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-business-strategy-ops"></a>
#### 💼 Business Strategy & Operations (3)

_Business planning, day-one operations, SOPs, supplier sourcing, pricing strategy, and unit-economics synthesis._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Founder Ops](skills/founder-ops) | Builds day-one business operations: daily cycle, suppliers, staffing rotas, SOPs, minimal tool stack, permit checklists, and a risk register. | `MIT` | 5,664 | [`PASS`](skills/founder-ops/AUDIT.md) (2026-12-02) |
| [Founder Plan](skills/founder-plan) | Compiles founder research into a markdown business plan, summary, and one-pager with a deterministic profitability verdict via compile.py. | `MIT` | 5,664 | [`PASS_WITH_NOTES`](skills/founder-plan/AUDIT.md) (2026-12-02) |
| [Founder Pricing](skills/founder-pricing) | Determines launch pricing using Van Westendorp price-sensitivity analysis, competitor benchmarks, unit economics, and good/better/best tiers. | `MIT` | 5,664 | [`PASS`](skills/founder-pricing/AUDIT.md) (2026-12-02) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-agent-memory-context"></a>
#### 🧠 Agent Memory & Knowledge Graph (1)

_Persistent AI assistant memory, knowledge graphs, entity-relation stores, and cross-session context retention tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Planning with Files](skills/planning-with-files) | Persistent file-based working memory and crash-proof planning (task_plan.md, findings.md, progress.md) with SHA-256 plan attestation, nonce-framed hook injection, and opt-in session catchup. | `MIT` | 28,445 | [`PASS_WITH_NOTES`](skills/planning-with-files/AUDIT.md) (2026-12-09) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-reverse-engineering"></a>
#### 🔬 Reverse Engineering & Binary Analysis (1)

_Binary disassembly, decompilation, firmware analysis, debugging, and reverse-engineering workflows for native executables._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CTF Reverse Engineering](skills/ctf-reverse) | Binary, APK, WASM, firmware, and custom VM reverse-engineering playbook covering Ghidra/IDA/radare2 static decompilation, Frida/GDB debugging, angr/Unicorn/Qiling solving, and anti-analysis bypasses. | `MIT` | 3,859 | [`PASS_WITH_NOTES`](skills/ctf-reverse/AUDIT.md) (2026-12-10) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-game-development"></a>
#### 🎮 Game Development & 3D Engines (1)

_Game engine integrations, scene and asset automation, shader/material pipelines, and interactive 3D runtime tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Godogen Engine Guide](skills/godogen-engine-guide) | Engine selection, project scaffolding, build gates, silent-failure pitfalls, and deterministic headless video/screenshot capture recipes across Godot 4 (C#/GDScript), Bevy, Babylon.js, three.js, and HTML. | `MIT` | 7,613 | [`PASS`](skills/godogen-engine-guide/AUDIT.md) (2026-12-10) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-osint-global-intelligence"></a>
#### 🛰️ OSINT & Global Intelligence (1)

_Open-source intelligence (OSINT), geopolitical risk monitoring, defense/aviation/maritime tracking, disaster alerts, and multi-domain situational awareness._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Email Domain Security](skills/email-domain-security) | Passive DNS spoofability verdict and SPF supply-chain audit reasoning across SPF, DMARC, DKIM alignment, RFC 7208 lookup limits, and dead-include takeover checks. | `MIT` | 3,284 | [`PASS`](skills/email-domain-security/AUDIT.md) (2026-12-12) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-diagramming-technical-visuals"></a>
#### 📐 Technical Diagramming & Visuals (3)

_Architecture diagrams, draw.io/SVG schematics, UML, ERDs, flowcharts, sequence diagrams, and infrastructure visualization._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Diagram Design](skills/diagram-design) | Create 54 types of editorial HTML/SVG diagrams (architecture, sequence, ER, Wardley, Gantt, Sankey) with geometry checks and .drawio/Mermaid/Excalidraw/PlantUML import. | `MIT` | 79,930 | [`PASS_WITH_NOTES`](skills/diagram-design/AUDIT.md) (2026-12-07) |
| [Draw.io Architecture Studio](skills/drawio-skill) | Generate, sync, query, review, and export editable .drawio architecture, UML, ERD, and infrastructure diagrams from natural language, code, Terraform/K8s, SQL, OpenAPI, and Protobuf. | `MIT` | 11,154 | [`PASS_WITH_NOTES`](skills/drawio-skill/AUDIT.md) (2026-12-07) |
| [Stack Diagram](skills/stack-diagram) | Generate cloud-architecture tech stack and service topology diagrams with official brand logos (AWS, GCP, Azure, K8s, CNCF, svgl) as self-contained HTML, PNG, or TSX. | `MIT` | 3,156 | [`PASS_WITH_NOTES`](skills/stack-diagram/AUDIT.md) (2026-12-08) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-book-document-translation"></a>
#### 📖 Book & Long-Form Translation (1)

_Full-book and long-document translation pipelines (PDF/EPUB/DOCX/Markdown) with chunking, glossary consistency, and bilingual e-book publishing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Translate Book](skills/translate-book) | Translate entire books (PDF/DOCX/EPUB/Markdown) via parallel sub-agents with term-consistency glossaries, selective re-translation, and bilingual HTML/EPUB/DOCX/PDF publishing. | `MIT` | 2,537 | [`PASS_WITH_NOTES`](skills/translate-book/AUDIT.md) (2026-12-08) |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-mental-models-perspectives"></a>
#### 🪞 Mental Models & Cognitive Distillation (1)

_Distilling mental models, decision heuristics, action playbooks, and verifiable persona perspectives from primary sources._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Nuwa (Cognitive & Mental Model Distillation)](skills/nuwa-skill) | Distills any person's or domain's primary-source mental models, action moves, decision heuristics, voice DNA, and holdout-verified boundaries into an executable perspective Skill. | `MIT` | 40,180 | [`PASS_WITH_NOTES`](skills/nuwa-skill/AUDIT.md) (2026-12-11) |

[↑ Back to Agent Skills Index](#catalog-skills)

<details>
<summary>More registered fine-grained sub-categories ready for curation (32) — click to view or recommend</summary>

New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).

- 🎙️ **Audio, Speech & Music** (`audio-speech-music`) — Speech-to-text transcription, TTS synthesis, podcast editing, and audio processing.
- 📁 **Local Filesystem Operations** (`local-filesystem-ops`) — Sandboxed local filesystem reading, writing, editing, directory traversal, and path-confined file management tools.
- 🕒 **Time & Timezone Utilities** (`time-timezone-utilities`) — Current time lookup, calendar/date calculation, and IANA timezone conversion utilities.
- 🎛️ **EDA & PCB Design** (`eda-pcb-design`) — Electronic design automation (EDA), schematic capture, PCB layout, routing, DRC/ERC verification, and hardware CAD workflows.
- ⚖️ **Legal Research & Statutory Law** (`legal-research-law`) — Statutory lookup, case-law precedent search, regulatory compliance research, and legal citation verification.
- 🚄 **Travel & Transportation** (`travel-transportation`) — Flight, rail, transit schedules, ticket availability, route planning, and travel booking lookups.
- 🧮 **Scientific & Engineering Computing** (`scientific-engineering-computing`) — Scientific computing, numerical simulation, MATLAB/Simulink automation, and engineering computation tools.
- 🏛️ **Government & Public Open Data** (`government-public-data`) — Government open data, legislation, public transparency, census, civic statistics, and public-sector APIs.
- 🎞️ **Multimodal Media Generation** (`multimodal-media-generation`) — AI servers and workflows combining speech synthesis, voice cloning, image generation, and video creation.
- 🏠 **Smart Home, IoT & Network Hardware** (`smart-home-iot`) — Smart home automation, IoT device hubs, physical security controllers, and local network hardware management.
- 🧱 **CMS & Website Builders** (`cms-website-management`) — WordPress, Elementor, headless CMS, visual page builders, and website content, plugin, and theme administration.
- 📏 **3D Modeling & CAD** (`3d-modeling-cad`) — 2D/3D computer-aided design (CAD), parametric modeling, AutoCAD/GstarCAD/ZWCAD automation, and technical drawing workflows.
- 🤝 **CRM & Sales Operations** (`crm-sales-ops`) — Customer relationship management (CRM), sales pipelines, leads, contacts, accounts, invoicing, and outbound campaign operations.
- ❤️ **Health, Fitness & Biometrics** (`health-fitness-tracking`) — Personal health metrics, Apple Health/wearable exports, sleep, workout, nutrition, and biometric analytics tools.
- 🚨 **SecOps & Threat Intelligence** (`secops-threat-intelligence`) — Security operations centers (SIEM/SOAR), cloud security posture management, alert triage, and cyber threat intelligence integrations.
- 🔗 **Workflow Automation & iPaaS** (`workflow-automation`) — No-code and low-code workflow automation platforms, iPaaS connectors, triggers, and automated task pipelines.
- 🔦 **Code Search & Intelligence** (`code-search-intelligence`) — Semantic code search, AST structural code querying, symbol dependency graphs, and codebase intelligence tools for developers and AI agents.
- 🗺️ **Maps & Geospatial** (`maps-geospatial`) — Geocoding, place search, routing, elevation, timezone, air quality, and geospatial location services.
- 🏭 **Industrial Automation & PLC** (`industrial-automation-plc`) — Industrial automation, PLC/SCADA programming, HMI engineering, and fieldbus/OPC UA control tools such as Siemens TIA Portal.
- 🧾 **Accounting & Bookkeeping** (`accounting-bookkeeping`) — Accounting, bookkeeping, invoicing, expense tracking, general ledger, and financial reporting integrations.
- 💰 **Personal Finance & Budgeting** (`personal-finance-budgeting`) — Personal banking, household budgeting, expense tracking, net worth, and personal wealth management tools.
- 📲 **SMS & Phone Verification** (`sms-phone-verification`) — Virtual phone number rental, SMS OTP verification code retrieval, and two-factor authentication utilities.
- 🖱️ **Desktop & GUI Automation** (`desktop-gui-automation`) — OS-level computer use, screen capture, accessibility tree inspection, OCR, and mouse/keyboard GUI automation across desktop applications.
- 💻 **IDE & Code Editor Integration** (`ide-code-editor`) — IDE extensions and code editor integrations exposing workspace diagnostics, AST/LSP symbols, refactoring, and editor automation.
- ⛓️ **Blockchain & Web3** (`blockchain-web3`) — EVM and multi-chain RPC querying, smart contract ABI interaction, token/NFT transfers, and on-chain wallet operations.
- 🧪 **API Integration & Testing** (`api-integration-testing`) — API collection management, OpenAPI/REST/GraphQL request execution, contract validation, and automated API integration testing.
- 🔑 **Secrets & Password Management** (`secrets-password-management`) — Password managers, encrypted vaults, secrets lifecycle management, TOTP/credential retrieval, and organization access administration.
- 📖 **Library Docs & Code Context** (`library-docs-context`) — Version-specific library documentation lookup, API references, upgrade guides, and framework source context for coding agents.
- 📅 **Project Scheduling & Gantt Roadmaps** (`project-scheduling-roadmaps`) — Gantt timelines, Critical Path Method (CPM) analysis, schedule health auditing (DCMA-14), dependency cascading, and project roadmap management.
- 👁️ **Video Analysis & Perception** (`video-analysis-perception`) — Video frame extraction, scene/silence analysis, YouTube subtitle parsing, and multimodal audio-visual comprehension for AI agents.
- 🧊 **3D Graphics, DCC & Rendering** (`3d-graphics-rendering`) — Digital content creation (DCC) 3D modeling, Blender automation, PBR materials, UV unwrapping, animation, and photorealistic rendering.
- 🦾 **Spatial 3D Reconstruction & Robotics** (`spatial-3d-robotics`) — 3D SLAM and Gaussian-splat scene reconstruction from video, spatial measurement, navigation planning, and robotics simulation or training exports (LeRobot, Isaac Sim, MuJoCo).

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers (By Domain)

High-rated MCP servers are shallow-cloned at a pinned upstream commit/version, audited across source code and dependency manifests, and published under `mcps/<slug>/` as **vetted, version-pinned configuration packages** (`mcp.json`, `README.md`, `SOURCE.json`, `AUDIT.md`).

<!-- CATALOG:MCPS:START -->
**Sub-Categories (click to jump):**

[🔎 Web Search & Scraping (`21`)](#mcps-web-search-scraping) · [🗄️ Databases & Storage (`19`)](#mcps-database-storage) · [📚 Knowledge Base & Collaboration (`17`)](#mcps-knowledge-base-notes) · [☁️ DevOps & Cloud Infrastructure (`15`)](#mcps-devops-cloud-infra) · [📈 Finance & Market Research (`11`)](#mcps-finance-research-quant) · [🔬 Reverse Engineering & Binary Analysis (`10`)](#mcps-reverse-engineering) · [🌐 Browser Automation (`9`)](#mcps-browser-automation) · [🌿 Git & Project Management (`9`)](#mcps-git-project-management) · [🔁 Agent Workflow & Orchestration (`9`)](#mcps-agent-workflow-orchestration) · [🧠 Agent Memory & Knowledge Graph (`9`)](#mcps-agent-memory-context) · [🎨 Frontend & UI Engineering (`8`)](#mcps-frontend-ui-design) · [🔌 MCP Server Development (`7`)](#mcps-mcp-server-development) · [📱 Mobile App Development (`7`)](#mcps-mobile-app-development) · [🎮 Game Development & 3D Engines (`7`)](#mcps-game-development) · [🎬 Video Creation & Editing (`6`)](#mcps-video-creation) · [🖼️ Image Generation & Visual Assets (`6`)](#mcps-image-generation-design) · [📝 Documents, Office & Publishing (`5`)](#mcps-document-writing-publishing) · [🖱️ Desktop & GUI Automation (`5`)](#mcps-desktop-gui-automation) · [📊 Data Analysis & Visualization (`4`)](#mcps-data-analysis-visualization) · [🛡️ Security & Compliance Audit (`4`)](#mcps-security-compliance-audit) · [📑 Academic Research & Papers (`4`)](#mcps-academic-research-papers) · [📢 Social Media & Content Distribution (`4`)](#mcps-social-media-marketing) · [📏 3D Modeling & CAD (`4`)](#mcps-3d-modeling-cad) · [🏗️ Architecture & Planning (`3`)](#mcps-architecture-planning) · [⚔️ Penetration Testing & Red Teaming (`3`)](#mcps-penetration-testing) · [📣 Digital Marketing & Paid Ads (`3`)](#mcps-digital-marketing-ads) · [📁 Local Filesystem Operations (`3`)](#mcps-local-filesystem-ops) · [🚄 Travel & Transportation (`3`)](#mcps-travel-transportation) · [🏠 Smart Home, IoT & Network Hardware (`3`)](#mcps-smart-home-iot) · [🐛 Debugging & Testing (`2`)](#mcps-debugging-testing) · [🎙️ Audio, Speech & Music (`2`)](#mcps-audio-speech-music) · [🎓 Education & Learning Guides (`2`)](#mcps-education-learning-guides) · [📡 Monitoring & Observability (`2`)](#mcps-monitoring-observability) · [🧭 SEO, AI Search & ASO (`2`)](#mcps-seo-search-marketing) · [⚙️ Backend & API Development (`2`)](#mcps-backend-api-development) · [🖥️ OS & System Utilities (`2`)](#mcps-os-system-utilities) · [🎛️ EDA & PCB Design (`2`)](#mcps-eda-pcb-design) · [⚖️ Legal Research & Statutory Law (`2`)](#mcps-legal-research-law) · [🏛️ Government & Public Open Data (`2`)](#mcps-government-public-data) · [🎞️ Multimodal Media Generation (`2`)](#mcps-multimodal-media-generation) · [🛰️ OSINT & Global Intelligence (`2`)](#mcps-osint-global-intelligence) · [🤝 CRM & Sales Operations (`2`)](#mcps-crm-sales-ops) · [🔦 Code Search & Intelligence (`2`)](#mcps-code-search-intelligence) · [🧾 Accounting & Bookkeeping (`2`)](#mcps-accounting-bookkeeping) · [💻 IDE & Code Editor Integration (`2`)](#mcps-ide-code-editor) · [🔍 Code Review & Refactoring (`1`)](#mcps-code-review-refactoring) · [🤖 AI/ML & Model Operations (`1`)](#mcps-ai-ml-model-ops) · [🧐 Critical Thinking & Verification (`1`)](#mcps-critical-thinking-verification) · [💳 Payments & E-Commerce (`1`)](#mcps-payment-ecommerce) · [📈 Marketing & Product Analytics (`1`)](#mcps-marketing-analytics) · [🚀 Marketing & Growth (`1`)](#mcps-marketing-growth) · [✅ Personal Productivity & Focus (`1`)](#mcps-personal-productivity) · [⚡ Systems Programming (`1`)](#mcps-systems-programming) · [💡 Startup Strategy & Validation (`1`)](#mcps-startup-business-validation) · [🕒 Time & Timezone Utilities (`1`)](#mcps-time-timezone-utilities) · [🧮 Scientific & Engineering Computing (`1`)](#mcps-scientific-engineering-computing) · [🧱 CMS & Website Builders (`1`)](#mcps-cms-website-management) · [❤️ Health, Fitness & Biometrics (`1`)](#mcps-health-fitness-tracking) · [🚨 SecOps & Threat Intelligence (`1`)](#mcps-secops-threat-intelligence) · [🗺️ Maps & Geospatial (`1`)](#mcps-maps-geospatial) · [🏭 Industrial Automation & PLC (`1`)](#mcps-industrial-automation-plc) · [💰 Personal Finance & Budgeting (`1`)](#mcps-personal-finance-budgeting) · [📲 SMS & Phone Verification (`1`)](#mcps-sms-phone-verification) · [⛓️ Blockchain & Web3 (`1`)](#mcps-blockchain-web3) · [🧪 API Integration & Testing (`1`)](#mcps-api-integration-testing) · [📖 Library Docs & Code Context (`1`)](#mcps-library-docs-context) · [📐 Technical Diagramming & Visuals (`1`)](#mcps-diagramming-technical-visuals) · [📅 Project Scheduling & Gantt Roadmaps (`1`)](#mcps-project-scheduling-roadmaps) · [👁️ Video Analysis & Perception (`1`)](#mcps-video-analysis-perception) · [🧊 3D Graphics, DCC & Rendering (`1`)](#mcps-3d-graphics-rendering) · [🦾 Spatial 3D Reconstruction & Robotics (`1`)](#mcps-spatial-3d-robotics)

<a id="mcps-architecture-planning"></a>
#### 🏗️ Architecture & Planning (3)

_Brainstorming, system design, technical specs, and structured task planning._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Sequential Thinking MCP Server](mcps/sequentialthinking-mcp) | Official MCP server offering a structured sequentialthinking tool for step-by-step problem solving, thought revision, branching, and hypothesis verification. | `MIT` | 92,428 | [`PASS`](mcps/sequentialthinking-mcp/AUDIT.md) (2026-12-02) |
| [AOCI-CODE MCP Server](mcps/aoci-code-mcp) | Local-first Go MCP server maintaining a persistent, Git-versioned codebase and database schema cognition index for coding agents. | `NOASSERTION` | 3,170 | [`PASS_WITH_NOTES`](mcps/aoci-code-mcp/AUDIT.md) (2026-12-02) |
| [Spec-Driven Development MCP Server](mcps/mcp-server-spec-driven-development) | MCP server providing structured prompts for spec-driven development workflows: EARS requirements, technical design, and code generation. | `MIT` | 440 | [`PASS`](mcps/mcp-server-spec-driven-development/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-debugging-testing"></a>
#### 🐛 Debugging & Testing (2)

_Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MCP Server for WinDbg](mcps/mcp-windbg) | Python MCP server bridging AI models with Windows cdb.exe/kd.exe for crash dump analysis, remote debugging, and kernel debugging. | `MIT` | 1,685 | [`PASS_WITH_NOTES`](mcps/mcp-windbg/AUDIT.md) (2026-12-02) |
| [MCP Server Tauri](mcps/mcp-server-tauri) | MCP server for Tauri v2 application development enabling UI automation, screenshots, DOM inspection, real-time IPC monitoring, and mobile/system log streaming. | `MIT` | 339 | [`PASS`](mcps/mcp-server-tauri/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-code-review-refactoring"></a>
#### 🔍 Code Review & Refactoring (1)

_PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Context+ MCP Server](mcps/contextplus-mcp) | Semantic codebase intelligence MCP server combining Tree-sitter AST, Ollama/OpenAI embeddings, blast-radius tracing, static analysis, and memory graphs. | `MIT` | 1,988 | [`PASS_WITH_NOTES`](mcps/contextplus-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-frontend-ui-design"></a>
#### 🎨 Frontend & UI Engineering (8)

_Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Talk to Figma MCP](mcps/cursor-talk-to-figma-mcp) | MCP server, local WebSocket relay, and Figma plugin enabling AI agents to inspect, annotate, and programmatically modify Figma designs. | `MIT` | 7,144 | [`PASS_WITH_NOTES`](mcps/cursor-talk-to-figma-mcp/AUDIT.md) (2026-12-02) |
| [Magic MCP (21st.dev)](mcps/magic-mcp) | Compatibility stdio-to-HTTP MCP proxy and plugin for 21st.dev to search React/Tailwind UI components, retrieve code, and generate UI with AI. | `ISC` | 6,714 | [`PASS_WITH_NOTES`](mcps/magic-mcp/AUDIT.md) (2026-12-02) |
| [Design Extract (designlang) MCP](mcps/design-extract-mcp) | Playwright-backed MCP server that extracts live site design systems into DTCG tokens, Tailwind, Figma, and UI brand drift checks. | `MIT` | 5,250 | [`PASS_WITH_NOTES`](mcps/design-extract-mcp/AUDIT.md) (2026-12-02) |
| [shadcn/ui v4 MCP Server](mcps/shadcn-ui-mcp-server) | MCP server giving AI assistants access to shadcn/ui v4 component source, demos, blocks, and metadata for React, Svelte, Vue, and React Native. | `MIT` | 3,114 | [`PASS`](mcps/shadcn-ui-mcp-server/AUDIT.md) (2026-12-02) |
| [Figma MCP Server Guide](mcps/mcp-server-guide) | Official remote Streamable HTTP Figma MCP server bringing design context, variables, Code Connect, and canvas tools into AI coding workflows. | `NOASSERTION` | 2,252 | [`PASS_WITH_NOTES`](mcps/mcp-server-guide/AUDIT.md) (2026-12-02) |
| [Figwright MCP](mcps/figwright-mcp) | Free bidirectional Figma MCP server pairing with a local Figma plugin to convert designs to code and author canvas layouts. | `MIT` | 1,615 | [`PASS_WITH_NOTES`](mcps/figwright-mcp/AUDIT.md) (2026-12-02) |
| [Figma MCP Bridge](mcps/figma-mcp-bridge) | Figma desktop plugin and MCP server streaming live Figma and FigJam document data over local WebSocket, bypassing REST API rate limits. | `MIT` | 981 | [`PASS_WITH_NOTES`](mcps/figma-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Next.js DevTools MCP](mcps/next-devtools-mcp) | Official Vercel MCP server connecting coding agents to running Next.js 16+ dev servers for live errors, routes, logs, and versioned docs. | `MIT` | 836 | [`PASS_WITH_NOTES`](mcps/next-devtools-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-browser-automation"></a>
#### 🌐 Browser Automation (9)

_Headless or interactive browser control, DOM inspection, form flows, and E2E automation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Chrome DevTools MCP](mcps/chrome-devtools-mcp) | Official Google MCP server for live Chrome DevTools debugging, DOM/network inspection, Puppeteer automation, and performance tracing. | `Apache-2.0` | 60,128 | [`PASS_WITH_NOTES`](mcps/chrome-devtools-mcp/AUDIT.md) (2026-12-02) |
| [Playwright MCP](mcps/playwright-mcp) | Official Microsoft Playwright MCP server enabling browser automation via structured accessibility snapshots. | `Apache-2.0` | 40,401 | [`PASS_WITH_NOTES`](mcps/playwright-mcp/AUDIT.md) (2026-12-02) |
| [Browser MCP](mcps/mcp) | Local MCP server and daemon that lets AI agents automate tabs in your live Chrome browser via a paired MV3 extension and Playwright. | `Apache-2.0` | 7,436 | [`PASS_WITH_NOTES`](mcps/mcp/AUDIT.md) (2026-12-02) |
| [BrowserTools MCP](mcps/browser-tools-mcp) | MCP server and Chrome extension streaming console logs, network traffic, screenshots, and Lighthouse audits from your logged-in Chrome session. | `MIT` | 7,347 | [`PASS_WITH_NOTES`](mcps/browser-tools-mcp/AUDIT.md) (2026-12-02) |
| [Stealth Browser MCP](mcps/stealth-browser-mcp) | Stealth Chrome/CDP browser automation MCP server using nodriver with DOM cloning, network interception, and modular tools. | `MIT` | 3,403 | [`PASS_WITH_NOTES`](mcps/stealth-browser-mcp/AUDIT.md) (2026-12-02) |
| [Ui.Vision RPA MCP Server](mcps/rpa-mcp) | Browser and desktop RPA MCP server via Ui.Vision extension with OCR, image recognition, JS macro automation, and real mouse/keyboard input. | `AGPL-family` | 2,114 | [`PASS_WITH_NOTES`](mcps/rpa-mcp/AUDIT.md) (2026-12-02) |
| [Browser Use MCP Server](mcps/browser-use-mcp-server) | MCP server enabling AI agents to automate web browsers asynchronously using browser-use, Playwright, and OpenAI models with SSE and stdio support. | `MIT` | 849 | [`PASS_WITH_NOTES`](mcps/browser-use-mcp-server/AUDIT.md) (2026-12-02) |
| [axuse MCP](mcps/axuse-mcp) | Zero-dependency Node.js MCP server for accessibility-first browser (CDP) and desktop automation with element refs and tree diffs. | `NOASSERTION` | 815 | [`PASS_WITH_NOTES`](mcps/axuse-mcp/AUDIT.md) (2026-12-02) |
| [Puppeteer MCP Server](mcps/puppeteer-mcp-server) | Puppeteer-based MCP server for browser automation, screenshots, DOM interaction, JS evaluation, and active Chrome tab attachment. | `MIT` | 492 | [`PASS_WITH_NOTES`](mcps/puppeteer-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 Web Search & Scraping (21)

_Web search, Markdown extraction, site crawling/mapping, and structured web data collection._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Scrapling MCP Server](mcps/scrapling-mcp) | 17-tool web scraping and stealth browser MCP server supporting TLS fingerprint impersonation, persistent sessions, ARIA snapshots, and sanitized Markdown extraction. | `BSD-3-Clause` | 108,030 | [`PASS_WITH_NOTES`](mcps/scrapling-mcp/AUDIT.md) (2026-12-05) |
| [Fetch MCP Server](mcps/fetch-mcp) | Official MCP server for fetching web URLs and converting HTML to Markdown, featuring robots.txt compliance, response size caps, and private-IP SSRF guards. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/fetch-mcp/AUDIT.md) (2026-12-02) |
| [Douyin & TikTok Download API MCP](mcps/douyin-tiktok-download-api-mcp) | Self-hosted MCP and REST server for Douyin, TikTok, and Bilibili data extraction, watermark-free media downloads, and offline transcription. | `Apache-2.0` | 21,690 | [`PASS_WITH_NOTES`](mcps/douyin-tiktok-download-api-mcp/AUDIT.md) (2026-12-02) |
| [Apify MCP Server](mcps/apify-mcp-server) | Official Apify MCP server giving AI agents access to thousands of Apify Store scrapers, crawlers, web search/fetch tools, and cloud datasets. | `MIT` | 18,857 | [`PASS_WITH_NOTES`](mcps/apify-mcp-server/AUDIT.md) (2026-12-02) |
| [Firecrawl MCP Server](mcps/firecrawl-mcp) | Official Firecrawl MCP server for web search, Markdown scraping, crawling, mapping, and document parsing. | `MIT` | 7,972 | [`PASS_WITH_NOTES`](mcps/firecrawl-mcp/AUDIT.md) (2026-12-02) |
| [Exa MCP Server](mcps/exa-mcp-server) | Official Exa MCP server connecting AI agents to Exa web search, webpage fetching, code context, and deep research workflows. | `MIT` | 5,289 | [`PASS_WITH_NOTES`](mcps/exa-mcp-server/AUDIT.md) (2026-12-02) |
| [Deep Research MCP](mcps/deep-research-mcp) | Next.js deep research app exposing Streamable HTTP and SSE MCP endpoints for multi-LLM web search and report generation. | `MIT` | 4,690 | [`PASS_WITH_NOTES`](mcps/deep-research-mcp/AUDIT.md) (2026-12-02) |
| [Tavily MCP Server](mcps/tavily-mcp) | Official Tavily MCP server exposing real-time AI web search, URL content extraction, site crawling, site mapping, and multi-source deep research over stdio. | `MIT` | 2,511 | [`PASS_WITH_NOTES`](mcps/tavily-mcp/AUDIT.md) (2026-12-05) |
| [Webclaw MCP](mcps/webclaw-mcp) | Fast Rust-based local-first web scraping, crawling, mapping, and LLM-ready Markdown extraction MCP server with optional cloud fallback. | `GPL-family` | 2,465 | [`PASS_WITH_NOTES`](mcps/webclaw-mcp/AUDIT.md) (2026-12-02) |
| [Grounded Docs MCP Server](mcps/docs-mcp-server) | Local documentation indexer and search MCP server for websites, GitHub repos, npm/PyPI packages, and files with SQLite FTS and vector embeddings. | `MIT` | 1,931 | [`PASS_WITH_NOTES`](mcps/docs-mcp-server/AUDIT.md) (2026-12-02) |
| [Brave Search MCP Server](mcps/brave-search-mcp-server) | Official Brave Search MCP server providing web, local, news, image, and video search, LLM context, and grounded Answers. | `MIT` | 1,604 | [`PASS`](mcps/brave-search-mcp-server/AUDIT.md) (2026-12-02) |
| [DuckDuckGo MCP Server](mcps/duckduckgo-mcp-server) | DuckDuckGo MCP server offering rate-limited web search and SSRF-guarded webpage fetching with clean text and Markdown parsing. | `MIT` | 1,598 | [`PASS`](mcps/duckduckgo-mcp-server/AUDIT.md) (2026-12-02) |
| [SearXNG MCP Server](mcps/mcp-searxng) | Privacy-respecting MCP server for SearXNG web search, pagination, and URL/PDF content extraction with SSRF protections. | `MIT` | 1,400 | [`PASS`](mcps/mcp-searxng/AUDIT.md) (2026-12-02) |
| [search2ai MCP](mcps/search2ai-mcp) | Self-hosted search gateway MCP server unifying web search, news, and page crawling across configurable providers with fallback. | `MIT` | 1,289 | [`PASS`](mcps/search2ai-mcp/AUDIT.md) (2026-12-02) |
| [Ref Tools MCP](mcps/ref-tools-mcp) | Token-efficient MCP server for searching public and private technical documentation and reading web pages as focused Markdown. | `MIT` | 1,188 | [`PASS`](mcps/ref-tools-mcp/AUDIT.md) (2026-12-02) |
| [RedNote MCP Server](mcps/rednote-mcp) | Playwright-based MCP server for searching Xiaohongshu (RedNote) notes and retrieving note content and comments. | `MIT` | 1,136 | [`PASS_WITH_NOTES`](mcps/rednote-mcp/AUDIT.md) (2026-12-02) |
| [EveryInfra MCP Server](mcps/everyinfra-agent-plugins-mcp) | Remote Streamable HTTP MCP server and skills for structured scraping across 100+ platforms, web search, and CAPTCHA solving. | `Apache-2.0` | 1,116 | [`PASS_WITH_NOTES`](mcps/everyinfra-agent-plugins-mcp/AUDIT.md) (2026-12-02) |
| [x-reader MCP](mcps/x-reader-mcp) | Universal Python MCP server reading X, YouTube, Bilibili, WeChat, Telegram, RSS, and web URLs with SSRF guards. | `MIT` | 996 | [`PASS_WITH_NOTES`](mcps/x-reader-mcp/AUDIT.md) (2026-12-02) |
| [ask-search MCP Server](mcps/ask-search-mcp) | Self-hosted web and news search MCP server and CLI wrapping SearxNG with optional Tavily API fallback, requiring no paid search key by default. | `MIT` | 539 | [`PASS`](mcps/ask-search-mcp/AUDIT.md) (2026-12-02) |
| [MCP Reddit Server](mcps/mcp-reddit) | MCP server for fetching hot Reddit threads, post details, and comment trees via redditwarp. | `MIT` | 439 | [`PASS`](mcps/mcp-reddit/AUDIT.md) (2026-12-02) |
| [MCP Omnisearch](mcps/mcp-omnisearch) | Unified MCP server exposing Tavily, Brave, Kagi, Exa, GitHub, Linkup, and Firecrawl search and extraction APIs through an isolated QuickJS Code Mode sandbox. | `MIT` | 359 | [`PASS`](mcps/mcp-omnisearch/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-video-creation"></a>
#### 🎬 Video Creation & Editing (6)

_AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [FFmpeg Skill MCP Server](mcps/ffmpeg-skill) | Local stdio MCP server exposing 41 FFmpeg video, audio, subtitle, loudness, and verification tools with a machine-readable contract and zero cloud uploads. | `MIT` | 14,523 | [`PASS_WITH_NOTES`](mcps/ffmpeg-skill/AUDIT.md) (2026-12-06) |
| [Adobe Premiere Pro MCP](mcps/adobe-premiere-pro-mcp) | Local MCP server and CEP bridge giving AI assistants 283 tools to inspect projects, edit timelines, manage audio, and export in Adobe Premiere Pro. | `MIT` | 974 | [`PASS_WITH_NOTES`](mcps/adobe-premiere-pro-mcp/AUDIT.md) (2026-12-02) |
| [After Effects MCP Server](mcps/after-effects-mcp) | MCP server controlling Adobe After Effects compositions, layers, keyframes, expressions, and effects via a local ExtendScript panel bridge. | `MIT` | 971 | [`PASS_WITH_NOTES`](mcps/after-effects-mcp/AUDIT.md) (2026-12-02) |
| [Flow MCP (Google Flow Studio)](mcps/flow-mcp) | Local MCP server driving Google Flow via Chrome CDP for AI video/image generation, local Kokoro/Gemini narration, and FFmpeg assembly. | `NOASSERTION` | 912 | [`PASS_WITH_NOTES`](mcps/flow-mcp/AUDIT.md) (2026-12-02) |
| [Manim MCP Server](mcps/manim-mcp-server) | Lightweight stdio MCP server that executes Manim Python scripts to render math and explainer animation videos locally. | `MIT` | 664 | [`PASS_WITH_NOTES`](mcps/manim-mcp-server/AUDIT.md) (2026-12-02) |
| [YouTube Transcript MCP Server](mcps/mcp-server-youtube-transcript) | MCP server extracting YouTube captions with ad-chapter filtering and optional TwelveLabs visual video analysis. | `MIT` | 610 | [`PASS`](mcps/mcp-server-youtube-transcript/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-image-generation-design"></a>
#### 🖼️ Image Generation & Visual Assets (6)

_AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Next AI Draw.io MCP](mcps/next-ai-draw-io-mcp) | MCP server for creating, editing, and exporting draw.io diagrams with a live browser preview, version history, and cloud icon libraries. | `Apache-2.0` | 37,294 | [`PASS_WITH_NOTES`](mcps/next-ai-draw-io-mcp/AUDIT.md) (2026-12-02) |
| [MeiGen AI Design MCP](mcps/meigen-ai-design-mcp) | Remote stdio MCP bridge to MeiGen AI Design for prompt inspiration discovery and AI image/video creation via OAuth or API key. | `MIT` | 1,814 | [`PASS_WITH_NOTES`](mcps/meigen-ai-design-mcp/AUDIT.md) (2026-12-02) |
| [Draw.io MCP Server](mcps/drawio-mcp-server) | MCP server and built-in editor for creating, inspecting, and exporting Draw.io (diagrams.net) flowcharts, architecture diagrams, and Mermaid charts. | `MIT` | 1,505 | [`PASS`](mcps/drawio-mcp-server/AUDIT.md) (2026-12-02) |
| [Aseprite MCP](mcps/aseprite-mcp) | Python MCP server giving AI assistants 123 tools to draw, animate, lint, and export pixel-art sprites in Aseprite. | `MIT` | 1,092 | [`PASS_WITH_NOTES`](mcps/aseprite-mcp/AUDIT.md) (2026-12-02) |
| [Nano Banana MCP Server](mcps/nanobanana-mcp-server) | Gemini-powered MCP server for AI image generation and editing with smart model selection, 4K output, Google Search grounding, and Files API support. | `MIT` | 408 | [`PASS_WITH_NOTES`](mcps/nanobanana-mcp-server/AUDIT.md) (2026-12-02) |
| [Photoshop MCP Server](mcps/photoshop-python-api-mcp-server) | Windows-only MCP server controlling Adobe Photoshop via COM APIs for document, layer, adjustment, and JSX script automation. | `MIT` | 363 | [`PASS_WITH_NOTES`](mcps/photoshop-python-api-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-audio-speech-music"></a>
#### 🎙️ Audio, Speech & Music (2)

_Speech-to-text transcription, TTS synthesis, podcast editing, and audio processing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Ableton Live MCP Server](mcps/ableton-mcp) | MCP server to control Ableton Live for creating MIDI/audio tracks, editing clips, loading instruments, and composing arrangements. | `MIT` | 3,485 | [`PASS_WITH_NOTES`](mcps/ableton-mcp/AUDIT.md) (2026-12-02) |
| [Spotify MCP Server](mcps/spotify-mcp-server) | Lightweight MCP server for controlling Spotify playback, searching tracks, and managing albums and playlists over stdio or HTTP. | `MIT` | 527 | [`PASS`](mcps/spotify-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-document-writing-publishing"></a>
#### 📝 Documents, Office & Publishing (5)

_PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Excel MCP Server](mcps/excel-mcp-server) | Python MCP server to create, read, and edit Excel workbooks with formulas, charts, and PivotTables without Excel. | `MIT` | 4,394 | [`PASS`](mcps/excel-mcp-server/AUDIT.md) (2026-12-02) |
| [kordoc MCP](mcps/kordoc-mcp) | Document parser and generator MCP server for HWP, HWPX, PDF, Office, and scanned images with OCR, form-filling, diffing, and SVG rendering. | `MIT` | 3,203 | [`PASS_WITH_NOTES`](mcps/kordoc-mcp/AUDIT.md) (2026-12-02) |
| [Markdownify MCP Server](mcps/markdownify-mcp) | MCP server for converting PDFs, images, audio, Office documents, web pages, YouTube transcripts, and Git repos into Markdown. | `MIT` | 3,008 | [`PASS_WITH_NOTES`](mcps/markdownify-mcp/AUDIT.md) (2026-12-02) |
| [anymd MCP](mcps/anymd-mcp) | Fast local Rust MCP server converting PDF, Office, EPUB, HTML, OCR images, and media to clean Markdown. | `MIT` | 1,084 | [`PASS`](mcps/anymd-mcp/AUDIT.md) (2026-12-02) |
| [Excel MCP Server](mcps/negokaz-excel-mcp-server) | Go-based MCP server to read, write, format, and manage MS Excel spreadsheets with Windows live editing. | `MIT` | 1,047 | [`PASS`](mcps/negokaz-excel-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-knowledge-base-notes"></a>
#### 📚 Knowledge Base & Collaboration (17)

_Wikis, note apps, calendars, mail, IM messaging, and team workspace integrations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Workspace MCP Server](mcps/google-workspace-mcp) | Full-featured Google Workspace MCP server for Gmail, Drive, Calendar, Docs, Sheets, Slides, Forms, Tasks, Contacts, and Chat with OAuth 2.1. | `MIT` | 3,612 | [`PASS_WITH_NOTES`](mcps/google-workspace-mcp/AUDIT.md) (2026-12-02) |
| [Slack MCP Server](mcps/slack-mcp-server) | Go-based MCP server for Slack workspaces supporting stdio/SSE/HTTP, OAuth or session tokens, smart history, DMs, search, and gated message posting. | `MIT` | 1,909 | [`PASS_WITH_NOTES`](mcps/slack-mcp-server/AUDIT.md) (2026-12-02) |
| [Arkon Enterprise Knowledge Hub MCP](mcps/arkon-mcp) | Self-hosted enterprise knowledge hub and FastMCP server compiling docs into a scoped wiki with RBAC, OAuth 2.1, and semantic pgvector search. | `NOASSERTION` | 1,533 | [`PASS_WITH_NOTES`](mcps/arkon-mcp/AUDIT.md) (2026-12-02) |
| [Microsoft 365 MCP Server](mcps/ms-365-mcp-server) | MCP server for Microsoft 365 and Office services via Microsoft Graph API, supporting Outlook, Calendar, OneDrive, Teams, SharePoint, and To Do. | `MIT` | 1,184 | [`PASS`](mcps/ms-365-mcp-server/AUDIT.md) (2026-12-02) |
| [ChatSum MCP Server](mcps/mcp-server-chatsum) | TypeScript MCP server for querying and summarizing chat messages stored in a local SQLite database. | `NOASSERTION` | 1,028 | [`PASS_WITH_NOTES`](mcps/mcp-server-chatsum/AUDIT.md) (2026-12-02) |
| [Notion MCP Server](mcps/mcp-notion-server) | Official-API Notion MCP server supporting page reading, schema-aware data source queries, editing, and interactive MCP Apps. | `MIT` | 926 | [`PASS`](mcps/mcp-notion-server/AUDIT.md) (2026-12-02) |
| [LINE Bot MCP Server](mcps/line-bot-mcp-server) | Official LINE Messaging API MCP server for AI agents to push or broadcast text/Flex messages, manage rich menus, and query LINE Official Account profiles and followers. | `Apache-2.0` | 809 | [`PASS_WITH_NOTES`](mcps/line-bot-mcp-server/AUDIT.md) (2026-12-02) |
| [Obsidian MCP Server](mcps/obsidian-mcp-server) | Read, search, and surgically edit Obsidian vault notes, headings, tags, and frontmatter via the Local REST API plugin with folder-scoped permissions. | `Apache-2.0` | 722 | [`PASS_WITH_NOTES`](mcps/obsidian-mcp-server/AUDIT.md) (2026-12-02) |
| [WeRead MCP Server](mcps/mcp-server-weread) | MCP server for WeRead (微信读书) to search your bookshelf, inspect reading progress, and export chapter-organized highlights, notes, and top reviews. | `MIT` | 588 | [`PASS_WITH_NOTES`](mcps/mcp-server-weread/AUDIT.md) (2026-12-02) |
| [Obsidian Semantic Vault MCP Plugin](mcps/obsidian-mcp-plugin) | Obsidian plugin embedding an authenticated Streamable HTTP MCP server inside Obsidian for vault CRUD, search, Dataview/Bases, and link-graph traversal. | `MIT` | 472 | [`PASS`](mcps/obsidian-mcp-plugin/AUDIT.md) (2026-12-02) |
| [Outlook / M365 MCP Server](mcps/outlook-mcp) | MCP server connecting AI assistants to Microsoft 365 (Outlook email/calendar, folders, rules, OneDrive, and Power Automate) via Graph API. | `NOASSERTION` | 461 | [`PASS_WITH_NOTES`](mcps/outlook-mcp/AUDIT.md) (2026-12-02) |
| [Nextcloud MCP Server](mcps/nextcloud-mcp-server) | MCP server connecting AI assistants to Nextcloud Notes, Calendar, Contacts, Files, Deck, Mail, and Collectives via 110+ tools. | `GPL-family` | 427 | [`PASS`](mcps/nextcloud-mcp-server/AUDIT.md) (2026-12-02) |
| [Email (IMAP/SMTP) MCP Server](mcps/mcp-email-server) | Cross-platform multi-account MCP email server to read, search, organize, and send email via IMAP and SMTP. | `BSD-3-Clause` | 416 | [`PASS`](mcps/mcp-email-server/AUDIT.md) (2026-12-02) |
| [WhatsApp MCP Server](mcps/whatsapp-mcp) | Local WhatsApp MCP server and Go bridge enabling AI assistants to search contacts, read chat history, transcribe voice notes, and send messages or media. | `MIT` | 354 | [`PASS`](mcps/whatsapp-mcp/AUDIT.md) (2026-12-02) |
| [MCP Documentation Server](mcps/mcp-documentation-server) | Local-first MCP knowledge base server with Orama hybrid search, local embeddings, PDF/MD/TXT ingestion, built-in Web UI, and optional Gemini AI search. | `MIT` | 347 | [`PASS_WITH_NOTES`](mcps/mcp-documentation-server/AUDIT.md) (2026-12-02) |
| [AFFiNE MCP Server](mcps/affine-mcp-server) | Model Context Protocol server for AFFiNE workspaces, documents, databases, and collaboration APIs over stdio or HTTP, supporting Cloud and self-hosted instances. | `MIT` | 339 | [`PASS`](mcps/affine-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP iCal Server](mcps/mcp-ical) | macOS Calendar MCP server built with PyObjC EventKit for listing calendars, searching schedules, and creating or updating calendar events. | `MIT` | 335 | [`PASS_WITH_NOTES`](mcps/mcp-ical/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-data-analysis-visualization"></a>
#### 📊 Data Analysis & Visualization (4)

_Exploratory data analysis, BI dashboards, chart generation, and statistical reporting._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MCP Server Chart](mcps/mcp-server-chart) | AntV MCP server generating 26+ charts, diagrams, pivot tables, and China maps via stdio, SSE, or Streamable HTTP. | `MIT` | 4,423 | [`PASS_WITH_NOTES`](mcps/mcp-server-chart/AUDIT.md) (2026-12-02) |
| [data.gouv.fr MCP Server](mcps/datagouv-mcp) | Official data.gouv.fr MCP server to search French national open datasets, inspect OpenAPI dataservices, and query tabular data. | `MIT` | 1,644 | [`PASS`](mcps/datagouv-mcp/AUDIT.md) (2026-12-02) |
| [Jupyter MCP Server](mcps/jupyter-mcp-server) | Real-time MCP server for AI agents to manage Jupyter Notebooks, execute cells, inspect multimodal outputs, and scale to code sandboxes. | `BSD-3-Clause` | 1,336 | [`PASS`](mcps/jupyter-mcp-server/AUDIT.md) (2026-12-02) |
| [dbt MCP Server](mcps/dbt-mcp) | Official dbt Labs MCP server for querying Semantic Layer metrics, SQL, lineage, Admin API, and dbt CLI workflows. | `Apache-2.0` | 626 | [`PASS`](mcps/dbt-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-database-storage"></a>
#### 🗄️ Databases & Storage (19)

_SQL/NoSQL databases, vector stores, object buckets, and cloud file drives._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [pRESTd Read-Only SQL MCP Server](mcps/prest-mcp) | Production Go server exposing instant REST and a read-only JSON-RPC MCP endpoint (/_mcp) over PostgreSQL and MySQL 8 with JWT auth, table ACL exposure controls, and 100-row query caps. | `MIT` | 4,641 | [`PASS_WITH_NOTES`](mcps/prest-mcp/AUDIT.md) (2026-12-10) |
| [DBHub Database MCP Server](mcps/dbhub-mcp) | Token-efficient multi-database MCP server supporting PostgreSQL, MySQL, SQLite, SQL Server, Oracle, MariaDB, and ClickHouse with SSH tunneling. | `MIT` | 4,036 | [`PASS_WITH_NOTES`](mcps/dbhub-mcp/AUDIT.md) (2026-12-02) |
| [Supabase MCP Server](mcps/supabase-mcp) | Official Supabase MCP server for querying Postgres databases, managing schema migrations, inspecting logs and advisors, and operating projects. | `Apache-2.0` | 3,032 | [`PASS_WITH_NOTES`](mcps/supabase-mcp/AUDIT.md) (2026-12-03) |
| [MCP Server for MySQL](mcps/mcp-server-mysql) | MySQL MCP server providing schema inspection and read-only SQL queries by default, with opt-in write flags and PII redaction. | `MIT` | 2,232 | [`PASS_WITH_NOTES`](mcps/mcp-server-mysql/AUDIT.md) (2026-12-02) |
| [pg-aiguide MCP Server](mcps/pg-aiguide-mcp) | TigerData MCP server for semantic search across PostgreSQL, TimescaleDB, and PostGIS manuals plus curated Postgres best-practice skills. | `Apache-2.0` | 1,890 | [`PASS`](mcps/pg-aiguide-mcp/AUDIT.md) (2026-12-02) |
| [MySQL MCP Server](mcps/mysql-mcp-server) | MCP server for secure MySQL database exploration, schema inspection, data sampling, and SQL query execution over STDIO or SSE. | `MIT` | 1,423 | [`PASS`](mcps/mysql-mcp-server/AUDIT.md) (2026-12-02) |
| [MongoDB MCP Server](mcps/mongodb-mcp-server) | Official MongoDB MCP server for querying, analyzing, and managing MongoDB databases and MongoDB Atlas clusters. | `Apache-2.0` | 1,168 | [`PASS`](mcps/mongodb-mcp-server/AUDIT.md) (2026-12-02) |
| [Neo4j Cypher MCP Server](mcps/mcp-neo4j-cypher) | Official Neo4j Labs MCP server for APOC graph schema inspection and EXPLAIN-checked Cypher read/write queries with query timeouts and token-limit truncation. | `MIT` | 997 | [`PASS_WITH_NOTES`](mcps/mcp-neo4j-cypher/AUDIT.md) (2026-12-12) |
| [Neon MCP Server](mcps/mcp-server-neon) | Official Neon Streamable HTTP MCP server for managing Neon Postgres projects, branches, SQL queries, and safe schema migrations. | `MIT` | 667 | [`PASS_WITH_NOTES`](mcps/mcp-server-neon/AUDIT.md) (2026-12-02) |
| [Auto Ontology MCP](mcps/auto-ontology-mcp) | Semantic layer for SQL databases and local SQLite/FTS5 personal knowledge base with Obsidian export—no external LLM API key required. | `Apache-2.0` | 572 | [`PASS`](mcps/auto-ontology-mcp/AUDIT.md) (2026-12-02) |
| [MotherDuck & DuckDB MCP Server](mcps/mcp-server-motherduck) | Official local MCP server for DuckDB and MotherDuck enabling SQL querying, catalog inspection, S3 attachment, and database switching. | `MIT` | 546 | [`PASS`](mcps/mcp-server-motherduck/AUDIT.md) (2026-12-02) |
| [PostgreSQL MCP Server (pg-mcp)](mcps/pg-mcp-server) | Read-only PostgreSQL MCP server over SSE supporting multi-database connection IDs, schema/data resources, query plans, and PostGIS/pgvector context. | `MIT` | 542 | [`PASS_WITH_NOTES`](mcps/pg-mcp-server/AUDIT.md) (2026-12-02) |
| [DB MCP Server](mcps/db-mcp-server) | Multi-database MCP server for MySQL, PostgreSQL, SQLite, Oracle, and TimescaleDB with schema inspection, SQL execution, transactions, and read-only guardrails. | `MIT` | 487 | [`PASS_WITH_NOTES`](mcps/db-mcp-server/AUDIT.md) (2026-12-02) |
| [Airtable MCP Server](mcps/airtable-mcp-server) | MCP server providing schema inspection and read/write access to Airtable bases, tables, fields, records, and comments. | `MIT` | 455 | [`PASS`](mcps/airtable-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Local RAG](mcps/mcp-local-rag) | Local-first RAG MCP server indexing PDF, DOCX, Markdown, and text files with LanceDB hybrid semantic and keyword search. | `MIT` | 440 | [`PASS`](mcps/mcp-local-rag/AUDIT.md) (2026-12-02) |
| [MCP Database Server](mcps/mcp-database-server) | Multi-database MCP server supporting SQLite, SQL Server, PostgreSQL, and MySQL with query, schema, CSV/JSON export, and insight memo tools. | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/mcp-database-server/AUDIT.md) (2026-12-02) |
| [Microsoft SQL Server MCP Server](mcps/mssql-mcp-server) | Microsoft SQL Server MCP server with fail-closed T-SQL read-only AST validation by default, optional write mode, and table resource browsing. | `MIT` | 406 | [`PASS`](mcps/mssql-mcp-server/AUDIT.md) (2026-12-02) |
| [Apache Doris MCP Server](mcps/doris-mcp-server) | Official read-only Apache Doris MCP server exposing catalog, bounded SQL query, cluster, pipeline, and governance tools. | `Apache-2.0` | 361 | [`PASS`](mcps/doris-mcp-server/AUDIT.md) (2026-12-02) |
| [Elasticsearch / OpenSearch MCP Server](mcps/elasticsearch-mcp-server) | FastMCP server for Elasticsearch (7.x-9.x) and OpenSearch search, indexing, alias, analyzer, and cluster operations. | `Apache-2.0` | 324 | [`PASS`](mcps/elasticsearch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-devops-cloud-infra"></a>
#### ☁️ DevOps & Cloud Infrastructure (15)

_Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Cloudflare MCP Server](mcps/mcp-server-cloudflare) | Official Cloudflare remote Streamable HTTP MCP servers for Docs, Browser Run, Containers, DEX, CASB, and Blog. | `Apache-2.0` | 4,508 | [`PASS_WITH_NOTES`](mcps/mcp-server-cloudflare/AUDIT.md) (2026-12-02) |
| [Kubernetes MCP Server](mcps/kubernetes-mcp-server) | Native Go MCP server for managing Kubernetes and OpenShift clusters, pods, Helm charts, Tekton pipelines, and OpenTelemetry observability. | `Apache-2.0` | 2,298 | [`PASS_WITH_NOTES`](mcps/kubernetes-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Server Kubernetes](mcps/mcp-server-kubernetes) | TypeScript MCP server for Kubernetes and Helm operations with argv-injection guards, secret masking, and read-only modes. | `MIT` | 1,617 | [`PASS_WITH_NOTES`](mcps/mcp-server-kubernetes/AUDIT.md) (2026-12-02) |
| [Terraform MCP Server](mcps/terraform-mcp-server) | Official HashiCorp MCP server for Terraform Registry lookups, IaC module/provider docs, and HCP Terraform or Enterprise workspace automation. | `MPL-2.0` | 1,564 | [`PASS`](mcps/terraform-mcp-server/AUDIT.md) (2026-12-02) |
| [Cloudflare MCP Server](mcps/cloudflare-mcp) | Official Cloudflare API MCP server powered by Code Mode for searching endpoints and executing sandboxed API calls. | `Apache-2.0` | 1,223 | [`PASS`](mcps/cloudflare-mcp/AUDIT.md) (2026-12-02) |
| [StackQL MCP Server](mcps/stackql-mcp) | Official SQL-native MCP server to query, provision, and operate 40+ cloud and SaaS providers safely. | `MIT` | 1,145 | [`PASS_WITH_NOTES`](mcps/stackql-mcp/AUDIT.md) (2026-12-02) |
| [SSH MCP Server](mcps/ssh-mcp-server) | SSH and SFTP MCP server with ~/.ssh/config support, command allowlists, file transfer, and background job control. | `ISC` | 1,104 | [`PASS_WITH_NOTES`](mcps/ssh-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP-NixOS](mcps/mcp-nixos) | FastMCP server querying live NixOS packages, options, Home Manager, nix-darwin, FlakeHub, NixOS Wiki, and NixHub version history. | `MIT` | 893 | [`PASS_WITH_NOTES`](mcps/mcp-nixos/AUDIT.md) (2026-12-02) |
| [Docker MCP Server](mcps/mcp-server-docker) | Python MCP server using the Docker SDK to manage containers, images, networks, and volumes over stdio or SSH, with compose prompt workflows and container log/stats resources. | `GPL-family` | 762 | [`PASS_WITH_NOTES`](mcps/mcp-server-docker/AUDIT.md) (2026-12-02) |
| [ProxmoxMCP-Plus](mcps/proxmoxmcp-plus) | MCP and OpenAPI server to manage Proxmox VE VMs, LXCs, snapshots, backups, and storage with command policies and persistent job tracking. | `MIT` | 682 | [`PASS_WITH_NOTES`](mcps/proxmoxmcp-plus/AUDIT.md) (2026-12-02) |
| [Secure MCP Tunnel Client & Tunnel MCP](mcps/tunnel-client-mcp) | Official OpenAI Secure MCP Tunnel client and bundled tunnel-mcp stdio server to expose private MCP servers without inbound firewall rules. | `Apache-2.0` | 670 | [`PASS_WITH_NOTES`](mcps/tunnel-client-mcp/AUDIT.md) (2026-12-02) |
| [Coolify MCP Server](mcps/coolify-mcp) | MCP server for managing self-hosted Coolify PaaS infrastructure with 46 diagnostic, deployment, and config tools. | `MIT` | 632 | [`PASS`](mcps/coolify-mcp/AUDIT.md) (2026-12-02) |
| [Argo CD MCP Server](mcps/mcp-for-argocd) | Official Argo CD MCP server for inspecting clusters, managing applications, syncing GitOps state, and reading pod logs. | `Apache-2.0` | 612 | [`PASS`](mcps/mcp-for-argocd/AUDIT.md) (2026-12-02) |
| [MCP Server Gateway](mcps/mcp-server-gateway) | Enterprise MCP gateway and OAuth-secured MCP server stack with Redis sessions, PII/secret guardrails, and Docker Compose quick start. | `Apache-2.0` | 584 | [`PASS`](mcps/mcp-server-gateway/AUDIT.md) (2026-12-02) |
| [MCP SSH Manager](mcps/mcp-ssh-manager) | MCP server for executing commands, transferring files, managing databases, and monitoring servers over SSH with approval gates. | `MIT` | 559 | [`PASS_WITH_NOTES`](mcps/mcp-ssh-manager/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-git-project-management"></a>
#### 🌿 Git & Project Management (9)

_GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Git MCP Server](mcps/git-mcp) | Official MCP server for inspecting status, diffs, logs, branches, and remotes, and committing, staging, checking out, or merging Git repositories. | `MIT` | 92,428 | [`PASS`](mcps/git-mcp/AUDIT.md) (2026-12-02) |
| [GitHub MCP Server](mcps/github-mcp-server) | Official GitHub MCP server for repository browsing, code search, issue and PR automation, GitHub Actions workflow diagnostics, and security alert triage. | `MIT` | 34,944 | [`PASS`](mcps/github-mcp-server/AUDIT.md) (2026-12-04) |
| [MCP Atlassian (Jira & Confluence)](mcps/mcp-atlassian) | Self-hosted Python MCP server for Jira and Confluence (Cloud and Server/Data Center) exposing 98 tools for JQL/CQL search, issue transitions, and wiki page management. | `MIT` | 6,200 | [`PASS_WITH_NOTES`](mcps/mcp-atlassian/AUDIT.md) (2026-12-11) |
| [GitLab MCP Server](mcps/gitlab-mcp) | GitLab MCP server offering 291 tools for merge requests, issues, CI pipelines, repositories, and wikis with progressive tool discovery. | `MIT` | 2,133 | [`PASS_WITH_NOTES`](mcps/gitlab-mcp/AUDIT.md) (2026-12-02) |
| [Atlassian MCP Server](mcps/atlassian-mcp-server) | Official remote Atlassian MCP server connecting Jira, Confluence, JSM, Bitbucket, Compass, and Loom via OAuth 2.1 or API tokens. | `Apache-2.0` | 1,204 | [`PASS_WITH_NOTES`](mcps/atlassian-mcp-server/AUDIT.md) (2026-12-02) |
| [Trello MCP Server](mcps/mcp-server-trello) | MCP server for Trello boards, lists, cards, checklists, custom fields, and attachments with built-in rate limiting and workspace scoping. | `MIT` | 447 | [`PASS_WITH_NOTES`](mcps/mcp-server-trello/AUDIT.md) (2026-12-02) |
| [Azure DevOps MCP Server](mcps/mcp-server-azure-devops) | Azure DevOps MCP server with 77 tools across work items, repos, PRs, pipelines, wikis, test plans, and built-in Spotlighting security. | `MIT` | 406 | [`PASS_WITH_NOTES`](mcps/mcp-server-azure-devops/AUDIT.md) (2026-12-02) |
| [Plane MCP Server](mcps/plane-mcp-server) | Official Plane MCP server with 33 tools to manage projects, work items, cycles, modules, releases, and PQL queries. | `MIT` | 379 | [`PASS`](mcps/plane-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Git Ingest](mcps/mcp-git-ingest) | MCP server that clones Git repositories to inspect directory trees and read repository files with symlink-escape and host-allowlist hardening. | `MIT` | 315 | [`PASS_WITH_NOTES`](mcps/mcp-git-ingest/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-ai-ml-model-ops"></a>
#### 🤖 AI/ML & Model Operations (1)

_Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Hugging Face MCP Server](mcps/hf-mcp-server) | Official Hugging Face MCP server connecting LLMs to Hub models, datasets, papers, Gradio Spaces, and Jobs. | `MIT` | 326 | [`PASS`](mcps/hf-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-security-compliance-audit"></a>
#### 🛡️ Security & Compliance Audit (4)

_Static analysis, supply-chain auditing, secret scanning, and vulnerability triage._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [BLA (Blind LLM Agents) MCP](mcps/bla-mcp) | CLI and MCP server for auditing and hardening JS, WASM, Python, SQLite, ASAR, and native builds against AI reverse-engineering agents. | `MIT` | 7,460 | [`PASS_WITH_NOTES`](mcps/bla-mcp/AUDIT.md) (2026-12-02) |
| [jshookmcp](mcps/jshookmcp) | Search-first MCP server for authorized JavaScript reverse engineering, CDP debugging, deobfuscation, WASM analysis, and network inspection. | `GPL-family` | 2,140 | [`PASS_WITH_NOTES`](mcps/jshookmcp/AUDIT.md) (2026-12-02) |
| [CVE MCP Server](mcps/cve-mcp-server) | Security intelligence MCP server with 28 tools across 24 APIs for CVE triage, CVSS/EPSS/KEV risk scoring, threat intel, and dependency scanning. | `Apache-2.0` | 1,798 | [`PASS`](mcps/cve-mcp-server/AUDIT.md) (2026-12-02) |
| [SonarQube MCP Server](mcps/sonarqube-mcp-server) | Official SonarSource MCP server integrating SonarQube Server and Cloud for static code quality, vulnerability triage, and snippet security analysis. | `PROPRIETARY` | 697 | [`PASS_WITH_NOTES`](mcps/sonarqube-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-finance-research-quant"></a>
#### 📈 Finance & Market Research (11)

_Financial statements, valuation modeling, market data feeds, and investment research._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [TradingMCP](mcps/tradingmcp) | Python MCP server providing 13 market analysis, options, smart-money, walk-forward backtest, and Marketaux news sentiment tools. | `MIT` | 5,361 | [`PASS_WITH_NOTES`](mcps/tradingmcp/AUDIT.md) (2026-12-02) |
| [Financial Datasets MCP Server](mcps/mcp-server) | MCP server providing company financial statements, stock and crypto prices, SEC filings, and market news via the Financial Datasets API. | `MIT` | 2,332 | [`PASS`](mcps/mcp-server/AUDIT.md) (2026-12-02) |
| [AKTools MCP](mcps/aktools-mcp) | AKShare financial data MCP server enabling AI assistants to search interfaces, inspect schemas, and fetch or export market datasets. | `MIT` | 1,588 | [`PASS`](mcps/aktools-mcp/AUDIT.md) (2026-12-02) |
| [AI-Trader MCP Server](mcps/ai-trader-mcp) | Backtrader-powered algorithmic trading backtesting and multi-market data fetching MCP server with 20+ built-in strategies. | `GPL-family` | 1,146 | [`PASS_WITH_NOTES`](mcps/ai-trader-mcp/AUDIT.md) (2026-12-02) |
| [Alpaca MCP Server](mcps/alpaca-mcp-server) | Official Alpaca Trading API MCP server supporting stocks, ETFs, options, crypto, portfolio management, and market data. | `MIT` | 1,140 | [`PASS`](mcps/alpaca-mcp-server/AUDIT.md) (2026-12-02) |
| [FinanceMCP](mcps/financemcp) | Multi-market financial data MCP server integrating Tushare, Binance, Twingly, and Qveris for stocks, funds, macro indicators, and news. | `MIT` | 876 | [`PASS_WITH_NOTES`](mcps/financemcp/AUDIT.md) (2026-12-02) |
| [MetaTrader MCP Server](mcps/metatrader-mcp-server) | MCP server enabling AI assistants to query market data, inspect account balances, and execute or manage trades on MetaTrader 5. | `MIT` | 862 | [`PASS_WITH_NOTES`](mcps/metatrader-mcp-server/AUDIT.md) (2026-12-02) |
| [MaverickMCP](mcps/maverick-mcp) | Local stock market MCP server for Yahoo Finance data, technical indicators, portfolio tracking, and Python backtesting with no API key required for core tools. | `MIT` | 737 | [`PASS_WITH_NOTES`](mcps/maverick-mcp/AUDIT.md) (2026-12-02) |
| [SEC EDGAR MCP](mcps/sec-edgar-mcp) | MCP server for querying US SEC EDGAR company filings, XBRL financial statements, and Form 3/4/5 insider transactions. | `GPL-family` | 390 | [`PASS`](mcps/sec-edgar-mcp/AUDIT.md) (2026-12-02) |
| [Kite MCP Server](mcps/kite-mcp-server) | Official Zerodha Kite Connect MCP server for retrieving Indian market quotes, portfolio holdings, margins, and managing orders and GTT trades. | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/kite-mcp-server/AUDIT.md) (2026-12-02) |
| [Qanat MCP](mcps/qanat-mcp) | Point-in-time SEC EDGAR financial data platform and DuckDB/Parquet MCP server for computing company filing metrics and historical stock screens. | `MIT` | 336 | [`PASS_WITH_NOTES`](mcps/qanat-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-agent-workflow-orchestration"></a>
#### 🔁 Agent Workflow & Orchestration (9)

_Skill-routing protocols, multi-harness tool mappings, and agent execution orchestration._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [PAL MCP Server](mcps/pal-mcp-server) | Multi-model MCP orchestration server connecting coding agents to Gemini, OpenAI, Grok, OpenRouter, Ollama, and external AI CLIs. | `Apache-2.0` | 11,869 | [`PASS_WITH_NOTES`](mcps/pal-mcp-server/AUDIT.md) (2026-12-02) |
| [MCPHub](mcps/mcphub) | Self-hosted MCP gateway and control plane with semantic smart routing, per-user credentials, OAuth 2.0, logging, and a web dashboard. | `Apache-2.0` | 2,790 | [`PASS_WITH_NOTES`](mcps/mcphub/AUDIT.md) (2026-12-02) |
| [Gemini MCP Tool](mcps/gemini-mcp-tool) | MCP server enabling AI assistants to delegate large-codebase analysis, file inspection, and brainstorming to Google Gemini CLI or Antigravity CLI. | `MIT` | 2,316 | [`PASS_WITH_NOTES`](mcps/gemini-mcp-tool/AUDIT.md) (2026-12-02) |
| [n8n MCP Server](mcps/n8n-mcp-server) | TypeScript stdio MCP server for managing n8n workflows, executions, and webhooks via the n8n REST API. | `MIT` | 1,629 | [`PASS`](mcps/n8n-mcp-server/AUDIT.md) (2026-12-02) |
| [MCP Proxy Server (tbxark/mcp-proxy)](mcps/tbxark-mcp-proxy) | Go MCP proxy server aggregating multiple stdio, SSE, and streamable-HTTP MCP servers behind one HTTP endpoint with bearer auth, OAuth 2.1 token persistence, and tool filtering. | `MIT` | 749 | [`PASS`](mcps/tbxark-mcp-proxy/AUDIT.md) (2026-12-02) |
| [Codex MCP Server](mcps/codex-mcp-server) | Stdio MCP server wrapping OpenAI Codex CLI for AI coding assistance, multi-turn sessions, code review, and web search. | `NOASSERTION` | 650 | [`PASS_WITH_NOTES`](mcps/codex-mcp-server/AUDIT.md) (2026-12-02) |
| [Claw Orchestrator MCP Server](mcps/claw-orchestrator-mcp) | Multi-engine MCP orchestrator running Claude Code, Codex, OpenCode, and ACP coding agents with verification contracts. | `MIT` | 631 | [`PASS_WITH_NOTES`](mcps/claw-orchestrator-mcp/AUDIT.md) (2026-12-02) |
| [MCP Sequential Thinking Tools](mcps/mcp-sequentialthinking-tools) | Lightweight stdio MCP server for sequential reasoning scratchpads with session history, branching, revision tracking, and tool-plan validation. | `MIT` | 587 | [`PASS`](mcps/mcp-sequentialthinking-tools/AUDIT.md) (2026-12-02) |
| [MCP Hub](mcps/mcp-hub) | Centralized MCP server manager and unified `/mcp` proxy routing tools, resources, and prompts across multiple stdio and remote MCP servers. | `MIT` | 528 | [`PASS_WITH_NOTES`](mcps/mcp-hub/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-education-learning-guides"></a>
#### 🎓 Education & Learning Guides (2)

_Product onboarding, interactive tutorials, course recommendations, and learning resource discovery._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Anki MCP Server](mcps/anki-mcp-server) | MCP server for Anki flashcards via AnkiConnect with 53 tools for spaced-repetition review, deck management, note editing, and media handling. | `MIT` | 587 | [`PASS`](mcps/anki-mcp-server/AUDIT.md) (2026-12-02) |
| [Erick Wendel Contributions MCP Server](mcps/erickwendel-contributions-mcp) | MCP server querying Erick Wendel's public GraphQL API for conference talks, blog posts, videos, and speaker activity summaries. | `MIT` | 404 | [`PASS_WITH_NOTES`](mcps/erickwendel-contributions-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-critical-thinking-verification"></a>
#### 🧐 Critical Thinking & Verification (1)

_Fact-checking prompts, assumption probing, reasoning audits, and AI output discernment._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Vibe Check MCP Server](mcps/vibe-check-mcp-server) | Metacognitive AI agent oversight MCP server providing alignment interrupts, assumption probing, and pattern learning. | `MIT` | 507 | [`PASS_WITH_NOTES`](mcps/vibe-check-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-mcp-server-development"></a>
#### 🔌 MCP Server Development (7)

_Design, SDK implementation, schema validation, and evaluation harnesses for Model Context Protocol (MCP) servers._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Everything MCP Server](mcps/everything-mcp) | Official MCP reference test server exercising tools, resources, prompts, sampling, tasks, events, and both stdio and Streamable HTTP transports. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/everything-mcp/AUDIT.md) (2026-12-02) |
| [mcp-proxy](mcps/mcp-proxy) | Python bridge translating between stdio and SSE or Streamable HTTP MCP transports with Bearer auth, OAuth2, and named-server support. | `MIT` | 2,850 | [`PASS`](mcps/mcp-proxy/AUDIT.md) (2026-12-02) |
| [Unla MCP Gateway](mcps/unla-mcp) | Lightweight Go MCP gateway that transforms REST APIs and existing MCP servers into SSE and Streamable HTTP MCP endpoints via YAML config. | `MIT` | 2,270 | [`PASS_WITH_NOTES`](mcps/unla-mcp/AUDIT.md) (2026-12-02) |
| [MCP Tools](mcps/mcptools) | Go CLI and stdio MCP server toolkit for inspecting, mocking, shell-proxying, scaffolding, and guard-filtering MCP servers. | `MIT` | 1,634 | [`PASS_WITH_NOTES`](mcps/mcptools/AUDIT.md) (2026-12-02) |
| [MCP Server Bash SDK](mcps/mcp-server-bash-sdk) | Pure Bash MCP server SDK and runnable stdio/HTTP servers implementing the stateless 2026-07-28 MCP specification with only jq. | `MIT` | 517 | [`PASS_WITH_NOTES`](mcps/mcp-server-bash-sdk/AUDIT.md) (2026-12-02) |
| [Django MCP Server](mcps/django-mcp-server) | Django extension exposing ORM models, custom toolsets, and DRF APIs as MCP tools over WSGI/ASGI HTTP or stdio. | `MIT` | 392 | [`PASS_WITH_NOTES`](mcps/django-mcp-server/AUDIT.md) (2026-12-02) |
| [Paws-on-MCP](mcps/paws-on-mcp) | FastMCP reference server implementing MCP 2025-03-26 tools, resources, prompts, roots, and sampling with HackerNews/GitHub APIs. | `NOASSERTION` | 327 | [`PASS_WITH_NOTES`](mcps/paws-on-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-mobile-app-development"></a>
#### 📱 Mobile App Development (7)

_iOS, Android, React Native, Expo, and cross-platform mobile application engineering and performance._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Mobile MCP](mcps/mobile-mcp) | Cross-platform MCP server for automating iOS and Android simulators, emulators, and real devices via accessibility trees and screenshots. | `Apache-2.0` | 11,053 | [`PASS_WITH_NOTES`](mcps/mobile-mcp/AUDIT.md) (2026-12-02) |
| [MobileBuildMCP](mcps/mobilebuildmcp) | Sentry-maintained MCP server and CLI for building, testing, and managing iOS and macOS Xcode projects, simulators, and Apple devices. | `MIT` | 6,619 | [`PASS_WITH_NOTES`](mcps/mobilebuildmcp/AUDIT.md) (2026-12-02) |
| [Apple Docs MCP](mcps/apple-docs-mcp) | MCP server for searching Apple Developer Documentation, Swift/Objective-C APIs, frameworks, and WWDC 2014-2025 videos. | `MIT` | 1,391 | [`PASS`](mcps/apple-docs-mcp/AUDIT.md) (2026-12-02) |
| [Android MCP](mcps/android-mcp) | MCP server enabling AI agents to inspect UI trees, capture screenshots, and automate Android devices or emulators over ADB. | `MIT` | 941 | [`PASS`](mcps/android-mcp/AUDIT.md) (2026-12-02) |
| [Phone Harness MCP](mcps/phone-harness-mcp) | MCP server for controlling real cloud-hosted iPhones and Android emulators via screenshots, UI element inspection, taps, typing, and app actions. | `MIT` | 854 | [`PASS`](mcps/phone-harness-mcp/AUDIT.md) (2026-12-02) |
| [Android Pilot MCP](mcps/android-mcp-server) | MCP server driving Android devices and emulators via adb using element-ref UI snapshots, touch actions, screenshots, and adb shell. | `Apache-2.0` | 817 | [`PASS_WITH_NOTES`](mcps/android-mcp-server/AUDIT.md) (2026-12-02) |
| [Xcode MCP Server](mcps/xcode-mcp-server) | MCP server for macOS Xcode project management, builds, tests, iOS simulator control, SPM, and CocoaPods. | `MIT` | 385 | [`PASS_WITH_NOTES`](mcps/xcode-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-academic-research-papers"></a>
#### 📑 Academic Research & Papers (4)

_Academic paper lookup, arXiv/PDF/Markdown reading, citation metadata, and research literature workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [arXiv MCP Server](mcps/arxiv-mcp-server) | Local MCP server for arXiv literature workflows: search papers, download full text, read original LaTeX sections, and export BibTeX. | `Apache-2.0` | 3,317 | [`PASS`](mcps/arxiv-mcp-server/AUDIT.md) (2026-12-02) |
| [Zotero MCP](mcps/zotero-mcp) | Zotero 7+ plugin with an integrated local Streamable HTTP MCP server for literature search, PDF extraction, annotations, and citations. | `MIT` | 1,302 | [`PASS_WITH_NOTES`](mcps/zotero-mcp/AUDIT.md) (2026-12-02) |
| [Anna's Archive MCP Server](mcps/annas-mcp) | Go MCP server and CLI for searching books and academic articles on Anna's Archive and downloading documents with optional mirror selection. | `NOASSERTION` | 1,153 | [`PASS_WITH_NOTES`](mcps/annas-mcp/AUDIT.md) (2026-12-02) |
| [Google Scholar MCP Server](mcps/google-scholar-mcp-server) | MCP server for searching Google Scholar papers, advanced filters, and author citation profiles. | `NOASSERTION` | 436 | [`PASS_WITH_NOTES`](mcps/google-scholar-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-monitoring-observability"></a>
#### 📡 Monitoring & Observability (2)

_Application performance monitoring, telemetry instrumentation, metrics querying, error tracking, and distributed tracing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Nightingale (n9e) MCP Server](mcps/nightingale) | Built-in Streamable HTTP MCP server for Nightingale (n9e) observability, exposing alert rules, active/history alerts, silences, metrics, logs, datasources, and dashboards under caller RBAC. | `Apache-2.0` | 13,546 | [`PASS_WITH_NOTES`](mcps/nightingale/AUDIT.md) (2026-12-06) |
| [Grafana MCP Server](mcps/grafana-mcp) | Official Grafana MCP server for querying Prometheus, Loki, Tempo, and Pyroscope, inspecting dashboards, and managing alerts and incidents. | `Apache-2.0` | 3,727 | [`PASS_WITH_NOTES`](mcps/grafana-mcp/AUDIT.md) (2026-12-03) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-payment-ecommerce"></a>
#### 💳 Payments & E-Commerce (1)

_Payment processing, billing, checkout, marketplace payouts, KYC onboarding, and e-commerce revenue workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [NorthCinder MCP Shopping Agent](mcps/northcinder-mcp) | Local-first MCP shopping agent that compares multi-store product evidence, enforces neutral ranking, and requires signed buyer approval before checkout. | `MIT` | 1,149 | [`PASS`](mcps/northcinder-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-seo-search-marketing"></a>
#### 🧭 SEO, AI Search & ASO (2)

_Technical SEO audits, keyword research, rank tracking, Search Console analytics, AI answer visibility (AEO/GEO), and App Store optimization._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Search Console MCP Server](mcps/mcp-gsc) | MCP server connecting Google Search Console to AI assistants for search analytics, URL inspection, sitemap management, and SEO insights. | `MIT` | 2,320 | [`PASS`](mcps/mcp-gsc/AUDIT.md) (2026-12-02) |
| [SEOMonster MCP Server](mcps/seo-monster-mcp) | Local, user-credential-driven SEO MCP server with 70 tools across Google Search Console, GA4, PageSpeed Insights, CrUX, Cloudflare, IndexNow, and AI citation tracking. | `MIT` | 480 | [`PASS`](mcps/seo-monster-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-marketing-analytics"></a>
#### 📈 Marketing & Product Analytics (1)

_Event tracking plans, GA4/GTM/PostHog instrumentation, UTM governance, and marketing attribution modeling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Analytics MCP Server](mcps/google-analytics-mcp) | Official Google Analytics MCP server (`analytics-mcp`) for querying GA4 account summaries, property metadata, standard/realtime/funnel/conversion reports, and opt-in property configuration. | `Apache-2.0` | 3,950 | [`PASS`](mcps/google-analytics-mcp/AUDIT.md) (2026-12-10) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-marketing-growth"></a>
#### 🚀 Marketing & Growth (1)

_Brand identity, positioning, B2B outbound, community-led growth, competitive intelligence, copywriting, and customer acquisition workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Reverse Engineer Marketing MCP](mcps/reverse-engineer-marketing-mcp) | Collect public marketing evidence (ads, pixels, SEO, social, Wayback, founders) from any URL via MCP to build evidence-cited growth playbooks. | `MIT` | 1,316 | [`PASS_WITH_NOTES`](mcps/reverse-engineer-marketing-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-personal-productivity"></a>
#### ✅ Personal Productivity & Focus (1)

_Cognitive accessibility, ADHD-friendly formatting, focus workflows, and personal task execution habits._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Todoist MCP Server](mcps/todoist-mcp-server) | MCP server for Todoist enabling natural language task creation, searching, updating, completion, and deletion via the Todoist REST API. | `MIT` | 392 | [`PASS`](mcps/todoist-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-backend-api-development"></a>
#### ⚙️ Backend & API Development (2)

_Backend service scaffolding, REST/GraphQL API design, routing, validation, and server-side framework patterns._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [OpenAPI MCP Server](mcps/openapi-mcp-server) | Streamable HTTP MCP server on Cloudflare Workers for exploring and summarizing OpenAPI specifications via openapisearch.com. | `MIT` | 906 | [`PASS_WITH_NOTES`](mcps/openapi-mcp-server/AUDIT.md) (2026-12-02) |
| [Rails MCP Server](mcps/rails-mcp-server) | Ruby gem MCP server for inspecting Ruby on Rails projects—routes, Active Record models, database schemas, controllers, and guides. | `MIT` | 574 | [`PASS`](mcps/rails-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-os-system-utilities"></a>
#### 🖥️ OS & System Utilities (2)

_Local operating system diagnostics, disk storage analysis, cache cleanup, and desktop maintenance tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CrossPaste MCP Server](mcps/crosspaste-desktop-mcp) | Local-only MCP server built into CrossPaste desktop clipboard manager, exposing history search, tags, stats, and item creation over HTTP/SSE. | `GPL-family` | 2,757 | [`PASS_WITH_NOTES`](mcps/crosspaste-desktop-mcp/AUDIT.md) (2026-12-02) |
| [Linux MCP Server](mcps/linux-mcp-server) | Official RHEL Lightspeed MCP server for read-only Linux diagnostics, systemd, logs, network, and PCP metrics over SSH. | `Apache-2.0` | 330 | [`PASS_WITH_NOTES`](mcps/linux-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-social-media-marketing"></a>
#### 📢 Social Media & Content Distribution (4)

_Social platform account management, video/article publishing, scheduling, and creator distribution workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Wenyan MCP Server](mcps/wenyan-mcp) | MCP server for formatting Markdown articles with built-in or custom themes and publishing drafts to WeChat Official Accounts. | `Apache-2.0` | 1,366 | [`PASS`](mcps/wenyan-mcp/AUDIT.md) (2026-12-02) |
| [Reddit MCP Buddy](mcps/reddit-mcp-buddy) | Clean Reddit MCP server for browsing subreddits, searching posts, analyzing users, and opt-in posting using existing approved Reddit API credentials. | `MIT` | 920 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-buddy/AUDIT.md) (2026-12-02) |
| [YouTube MCP Server](mcps/youtube-mcp-server) | MCP server for YouTube Data API v3 video search, transcripts, playlists, and creator/channel analytics. | `MIT` | 615 | [`PASS`](mcps/youtube-mcp-server/AUDIT.md) (2026-12-02) |
| [Reddit MCP Server](mcps/reddit-mcp-server) | Reddit MCP server supporting keyless reads via RSS and Arctic Shift plus OAuth-authenticated browsing, search, and rate-limited posting with bot-disclosure safeguards. | `MIT` | 352 | [`PASS_WITH_NOTES`](mcps/reddit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-systems-programming"></a>
#### ⚡ Systems Programming (1)

_Low-level systems programming, modern C/C++ or native code, memory management, SIMD, concurrency, and native build tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CPU Performance Engineering MCP](mcps/cpu-performance-engineering-mcp) | MCP server indexing primary-source CPU performance engineering papers, manuals, perf/compiler diagnostics, and reproducible C benchmarks. | `MIT` | 1,168 | [`PASS`](mcps/cpu-performance-engineering-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-penetration-testing"></a>
#### ⚔️ Penetration Testing & Red Teaming (3)

_Authorized penetration testing, red-team methodologies, offensive security tooling guides, and adversary simulation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [HexStrike AI MCP](mcps/hexstrike-ai-mcp) | FastMCP cybersecurity automation server bridging AI agents to 150+ local pentesting, recon, web, cloud, and CTF security tools. | `MIT` | 14,084 | [`PASS_WITH_NOTES`](mcps/hexstrike-ai-mcp/AUDIT.md) (2026-12-02) |
| [MCP Kali Server](mcps/mcp-kali-server) | FastMCP bridge connecting AI agents to a Kali Linux Flask API server for authorized penetration testing and CTF tool execution. | `MIT` | 889 | [`PASS_WITH_NOTES`](mcps/mcp-kali-server/AUDIT.md) (2026-12-02) |
| [BurpMCP-Ultra](mcps/burpmcp-ultra) | Native Kotlin MCP server extension for Burp Suite Pro exposing 149+ authorized web pentesting, fuzzing, and OOB tools. | `MIT` | 322 | [`PASS_WITH_NOTES`](mcps/burpmcp-ultra/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-digital-marketing-ads"></a>
#### 📣 Digital Marketing & Paid Ads (3)

_Paid advertising audits, campaign structure reviews, ad copy generation, and experiment analysis for Google, Meta, and performance marketing platforms._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Meta Ads MCP Server](mcps/meta-ads-mcp) | MCP server for Meta Ads (Facebook & Instagram) campaign management, creative testing, targeting, and performance insights. | `Apache-2.0` | 1,395 | [`PASS_WITH_NOTES`](mcps/meta-ads-mcp/AUDIT.md) (2026-12-02) |
| [Google Ads MCP Server](mcps/mcp-google-ads) | MCP server connecting Google Ads API v19 to analyze campaign metrics, keyword performance, ad creatives, and custom GAQL queries. | `MIT` | 727 | [`PASS_WITH_NOTES`](mcps/mcp-google-ads/AUDIT.md) (2026-12-02) |
| [Facebook Ad Library MCP](mcps/facebook-ads-library-mcp) | Self-hosted MCP server using Crawl4AI and headless Chromium to scrape public Facebook Ad Library listings and creatives without an API token. | `MIT` | 311 | [`PASS_WITH_NOTES`](mcps/facebook-ads-library-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-startup-business-validation"></a>
#### 💡 Startup Strategy & Validation (1)

_Startup idea stress-testing, market gap analysis, demand validation, positioning, pricing, and go-to-market planning._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Idea Reality MCP](mcps/idea-reality-mcp) | Pre-build reality check MCP server scanning GitHub, HN, npm, PyPI, and Stack Overflow to score existing competition and market trends. | `MIT` | 834 | [`PASS_WITH_NOTES`](mcps/idea-reality-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-local-filesystem-ops"></a>
#### 📁 Local Filesystem Operations (3)

_Sandboxed local filesystem reading, writing, editing, directory traversal, and path-confined file management tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Filesystem MCP Server](mcps/filesystem-mcp) | Official MCP server for reading, writing, editing, searching, and managing local files and directories confined to configured allowed or read-only paths. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/filesystem-mcp/AUDIT.md) (2026-12-02) |
| [Coding Tools MCP](mcps/coding-tools-mcp) | Workspace-confined MCP coding server providing file search, atomic patching, git inspection, and gated PTY command execution. | `Apache-2.0` | 1,230 | [`PASS_WITH_NOTES`](mcps/coding-tools-mcp/AUDIT.md) (2026-12-02) |
| [MCP Filesystem Server (Go)](mcps/mcp-filesystem-server) | Go MCP server for sandboxed local filesystem operations with strict allowed-directory and symlink validation. | `MIT` | 699 | [`PASS`](mcps/mcp-filesystem-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-agent-memory-context"></a>
#### 🧠 Agent Memory & Knowledge Graph (9)

_Persistent AI assistant memory, knowledge graphs, entity-relation stores, and cross-session context retention tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Memory MCP Server](mcps/memory-mcp) | Official MCP server providing persistent assistant memory backed by a local JSONL knowledge graph of entities, typed relations, and atomic observations. | `MIT` | 92,428 | [`PASS_WITH_NOTES`](mcps/memory-mcp/AUDIT.md) (2026-12-02) |
| [Engram MCP Server](mcps/engram-mcp) | Agent-agnostic persistent memory MCP server built as a single Go binary with SQLite + FTS5 search, session summaries, topic keys, and optional Git Sync. | `MIT` | 8,512 | [`PASS_WITH_NOTES`](mcps/engram-mcp/AUDIT.md) (2026-12-11) |
| [MCP Sequential Thinking](mcps/mcp-sequential-thinking) | Local MCP working-notes server for persistent sessions, decisions, evidence, and resumable tasks backed by SQLite storage. | `MIT` | 961 | [`PASS`](mcps/mcp-sequential-thinking/AUDIT.md) (2026-12-02) |
| [Memory Bank MCP Server](mcps/memory-bank-mcp) | MCP server for remote multi-project memory bank management with path-traversal protection and structured file operations. | `MIT` | 926 | [`PASS`](mcps/memory-bank-mcp/AUDIT.md) (2026-12-02) |
| [projectmem MCP](mcps/projectmem-mcp) | Local-first MCP memory server for coding agents that tracks issues, fix attempts, and decisions to warn before repeated dead ends. | `MIT` | 886 | [`PASS`](mcps/projectmem-mcp/AUDIT.md) (2026-12-02) |
| [OKF Agent Memory MCP](mcps/okf-agent-memory-mcp) | Git-native Go MCP server implementing Open Knowledge Format (OKF) persistent memory with sub-millisecond BM25 search. | `MIT` | 880 | [`PASS`](mcps/okf-agent-memory-mcp/AUDIT.md) (2026-12-02) |
| [MegaMemory MCP](mcps/megamemory-mcp) | MCP server providing a persistent, SQLite-backed project knowledge graph with local semantic embeddings for coding agents. | `MIT` | 853 | [`PASS`](mcps/megamemory-mcp/AUDIT.md) (2026-12-02) |
| [ATLAS MCP Server](mcps/atlas-mcp-server) | Neo4j-backed MCP server implementing a three-tier Projects, Tasks, and Knowledge graph architecture for LLM agent workflow and context management. | `Apache-2.0` | 481 | [`PASS`](mcps/atlas-mcp-server/AUDIT.md) (2026-12-02) |
| [Graphlit MCP Server](mcps/graphlit-mcp-server) | Official Graphlit MCP server for ingesting Slack, Discord, Notion, Drive, and repo data into a RAG-ready knowledge base. | `MIT` | 377 | [`PASS`](mcps/graphlit-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-time-timezone-utilities"></a>
#### 🕒 Time & Timezone Utilities (1)

_Current time lookup, calendar/date calculation, and IANA timezone conversion utilities._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Time MCP](mcps/time-mcp) | Official MCP reference server for current time lookup, elapsed time offsets, and IANA timezone conversions. | `MIT` | 92,428 | [`PASS`](mcps/time-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-reverse-engineering"></a>
#### 🔬 Reverse Engineering & Binary Analysis (10)

_Binary disassembly, decompilation, firmware analysis, debugging, and reverse-engineering workflows for native executables._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [IDA Pro MCP](mcps/ida-pro-mcp) | MCP server bridging IDA Pro and headless idalib workers to AI agents for disassembly, Hex-Rays decompilation, type recovery, and debugging. | `MIT` | 13,664 | [`PASS_WITH_NOTES`](mcps/ida-pro-mcp/AUDIT.md) (2026-12-02) |
| [Ghidra MCP Server](mcps/ghidra-mcp) | Production Ghidra MCP server and bridge exposing 200+ reverse engineering tools for decompilation, P-code analysis, disassembly, and debugging. | `Apache-2.0` | 6,412 | [`PASS_WITH_NOTES`](mcps/ghidra-mcp/AUDIT.md) (2026-12-02) |
| [JS Reverse MCP Server](mcps/js-reverse-mcp) | Agent-first JavaScript reverse-engineering MCP server with Chrome DevTools debugging, breakpoints, network/WebSocket tracing, and Patchright stealth. | `Apache-2.0` | 3,112 | [`PASS_WITH_NOTES`](mcps/js-reverse-mcp/AUDIT.md) (2026-12-02) |
| [x64dbg-MCP Server](mcps/x64dbg-mcp-server) | Native Zig MCP server plugin for x64dbg exposing 80+ reverse engineering and debugger tools over Streamable HTTP and SSE with Bearer auth. | `MIT` | 2,937 | [`PASS_WITH_NOTES`](mcps/x64dbg-mcp-server/AUDIT.md) (2026-12-02) |
| [Cheat Engine MCP Bridge](mcps/cheatengine-mcp-bridge) | Windows MCP bridge connecting AI agents to Cheat Engine for memory scanning, pointer chains, disassembly, debugging, and reverse engineering. | `MIT` | 1,883 | [`PASS_WITH_NOTES`](mcps/cheatengine-mcp-bridge/AUDIT.md) (2026-12-02) |
| [Reverify MCP Server](mcps/reverify-mcp) | Deterministic binary reverse-engineering MCP server that verifies structural claims against PE/ELF/Mach-O bytes with a durable ledger. | `MIT` | 1,358 | [`PASS_WITH_NOTES`](mcps/reverify-mcp/AUDIT.md) (2026-12-02) |
| [ReVa - Ghidra Reverse Engineering MCP](mcps/reverse-engineering-assistant-mcp) | Ghidra MCP server and stdio bridge (ReVa) enabling AI-assisted binary decompilation, cross-references, diffing, and PyGhidra scripting. | `Apache-2.0` | 990 | [`PASS_WITH_NOTES`](mcps/reverse-engineering-assistant-mcp/AUDIT.md) (2026-12-02) |
| [IDA Pro MCP Server (ida-mcp-rs)](mcps/ida-mcp-rs) | Headless IDA Pro MCP server in Rust with Hex-Rays decompilation, Apple DSC support, worker pooling, and IDAPython scripting. | `MIT` | 917 | [`PASS`](mcps/ida-mcp-rs/AUDIT.md) (2026-12-02) |
| [JADX MCP Server](mcps/jadx-mcp-server) | Python MCP server connecting to the JADX-AI-MCP GUI plugin for live Android APK decompilation, manifest inspection, refactoring, and debugging. | `Apache-2.0` | 864 | [`PASS_WITH_NOTES`](mcps/jadx-mcp-server/AUDIT.md) (2026-12-02) |
| [GhidrAssistMCP](mcps/ghidrassistmcp) | Native Ghidra 12+ extension exposing 103 reverse-engineering, decompilation, and project analysis tools via Streamable HTTP and SSE MCP. | `MIT` | 823 | [`PASS_WITH_NOTES`](mcps/ghidrassistmcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-eda-pcb-design"></a>
#### 🎛️ EDA & PCB Design (2)

_Electronic design automation (EDA), schematic capture, PCB layout, routing, DRC/ERC verification, and hardware CAD workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [KiCAD MCP Server](mcps/kicad-mcp-server) | KiCad 9/10 MCP server for schematic capture, PCB layout, autorouting, DRC/ERC checks, JLCPCB parts lookup, and Gerber/BOM exports. | `MIT` | 3,670 | [`PASS_WITH_NOTES`](mcps/kicad-mcp-server/AUDIT.md) (2026-12-02) |
| [EDA Agent MCP Server](mcps/eda-agent-mcp) | MCP server driving live Altium Designer, KiCad, and EasyEDA Pro sessions for schematic, PCB layout, and library automation. | `Apache-2.0` | 427 | [`PASS`](mcps/eda-agent-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-legal-research-law"></a>
#### ⚖️ Legal Research & Statutory Law (2)

_Statutory lookup, case-law precedent search, regulatory compliance research, and legal citation verification._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Korean Law MCP Server](mcps/korean-law-mcp) | MCP server and CLI for searching Korean statutes, precedents, ordinances, and treaties via the official 법제처 Open API with citation verification. | `MIT` | 2,955 | [`PASS`](mcps/korean-law-mcp/AUDIT.md) (2026-12-02) |
| [Taiwan Legal RAG MCP Server](mcps/tw-legal-rag-mcp) | Hosted Taiwan legal RAG MCP server and CLI for searching 22M+ court judgments, statutes, and agency rulings with citation checks. | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/tw-legal-rag-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-travel-transportation"></a>
#### 🚄 Travel & Transportation (3)

_Flight, rail, transit schedules, ticket availability, route planning, and travel booking lookups._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [12306-mcp](mcps/12306-mcp) | MCP server querying China Railway 12306 train tickets, station codes, transfer routes, and stop schedules over stdio or HTTP/SSE. | `MIT` | 2,485 | [`PASS`](mcps/12306-mcp/AUDIT.md) (2026-12-02) |
| [Airbnb Search MCP Server](mcps/mcp-server-airbnb) | MCP server for searching Airbnb listings and retrieving property details, amenities, and pricing with robots.txt compliance. | `MIT` | 569 | [`PASS`](mcps/mcp-server-airbnb/AUDIT.md) (2026-12-02) |
| [MCP Server 12306](mcps/mcp-server-12306) | MCP server for querying China Railway 12306 train tickets, fares, stations, routes, and transfers. | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/mcp-server-12306/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-game-development"></a>
#### 🎮 Game Development & 3D Engines (7)

_Game engine integrations, scene and asset automation, shader/material pipelines, and interactive 3D runtime tooling._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MCP Unity Server](mcps/mcp-unity) | MCP plugin and Node.js bridge connecting AI coding assistants to the Unity Editor for scene, GameObject, material, asset, and test automation. | `MIT` | 2,021 | [`PASS_WITH_NOTES`](mcps/mcp-unity/AUDIT.md) (2026-12-02) |
| [Cocos Creator MCP Server](mcps/cocos-mcp-server) | Cocos Creator 3.8.6+ editor extension exposing 50 consolidated HTTP MCP tools for scene, node, component, prefab, asset, and build automation. | `NOASSERTION` | 1,512 | [`PASS_WITH_NOTES`](mcps/cocos-mcp-server/AUDIT.md) (2026-12-02) |
| [Minecraft MCP Server](mcps/minecraft-mcp-server) | Mineflayer-powered MCP server that lets AI assistants control a Minecraft Java Edition bot for navigation, building, inventory, and chat. | `Apache-2.0` | 843 | [`PASS_WITH_NOTES`](mcps/minecraft-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP Server](mcps/godot-mcp) | Comprehensive Godot 4.x MCP server with 159 tools for scene editing, GDScript/C# validation, headless builds, and runtime debug. | `MIT` | 549 | [`PASS`](mcps/godot-mcp/AUDIT.md) (2026-12-02) |
| [AnkleBreaker Unity MCP Server](mcps/unity-mcp-server) | Multi-agent Unity Editor and Unity Hub MCP server offering 340+ tools for scenes, builds, profiling, and multiplayer testing. | `MIT` | 549 | [`PASS`](mcps/unity-mcp-server/AUDIT.md) (2026-12-02) |
| [Godot MCP](mcps/ivanmurzak-godot-mcp) | Godot 4.3+ .NET Editor MCP addon and CLI enabling AI agents to query and edit scenes, run RQL, compile C#, capture viewports, and inspect runtime logs. | `Apache-2.0` | 395 | [`PASS_WITH_NOTES`](mcps/ivanmurzak-godot-mcp/AUDIT.md) (2026-12-02) |
| [Funplay MCP for Unity](mcps/funplay-unity-mcp) | MIT-licensed Unity Editor HTTP MCP server (v0.7.9) providing 185 tools for scene authoring, UI audits, Play Mode input simulation, video capture, and guarded C# execution. | `MIT` | 339 | [`PASS_WITH_NOTES`](mcps/funplay-unity-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-scientific-engineering-computing"></a>
#### 🧮 Scientific & Engineering Computing (1)

_Scientific computing, numerical simulation, MATLAB/Simulink automation, and engineering computation tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MATLAB MCP Server](mcps/matlab-mcp-server) | Official MathWorks MCP server for starting MATLAB, running and testing MATLAB scripts, and performing static code analysis. | `BSD-2-Clause` | 1,901 | [`PASS_WITH_NOTES`](mcps/matlab-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-government-public-data"></a>
#### 🏛️ Government & Public Open Data (2)

_Government open data, legislation, public transparency, census, civic statistics, and public-sector APIs._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [mcp-brasil](mcps/mcp-brasil) | MCP server exposing 533 tools across 70 Brazilian public APIs and local DuckDB datasets covering economics, legislation, courts, and transparency. | `MIT` | 1,881 | [`PASS`](mcps/mcp-brasil/AUDIT.md) (2026-12-02) |
| [Korea Data.go.kr MCP Servers](mcps/data-go-mcp-servers) | Collection of Korean public data portal (data.go.kr) MCP servers for business registry, procurement, corporate financials, speeches, and MSDS. | `Apache-2.0` | 402 | [`PASS_WITH_NOTES`](mcps/data-go-mcp-servers/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-multimodal-media-generation"></a>
#### 🎞️ Multimodal Media Generation (2)

_AI servers and workflows combining speech synthesis, voice cloning, image generation, and video creation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [ComfyUI MCP Server](mcps/comfyui-mcp-server) | Lightweight Python MCP server for local ComfyUI supporting iterative AI image, audio, and video workflow generation. | `Apache-2.0` | 412 | [`PASS_WITH_NOTES`](mcps/comfyui-mcp-server/AUDIT.md) (2026-12-02) |
| [Comfy MCP](mcps/comfy-mcp) | Official Comfy-Org MCP server wrapping comfy-cli to run workflows, manage jobs, and inspect models in ComfyUI. | `AGPL-family` | 385 | [`PASS_WITH_NOTES`](mcps/comfy-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-smart-home-iot"></a>
#### 🏠 Smart Home, IoT & Network Hardware (3)

_Smart home automation, IoT device hubs, physical security controllers, and local network hardware management._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [UniFi MCP Server](mcps/unifi-mcp-server) | MCP server for UniFi Network, UniFi Protect, and UniFi Cloud APIs with role-based safety controls, dry-run gating, and optional fleet mode. | `Apache-2.0` | 401 | [`PASS`](mcps/unifi-mcp-server/AUDIT.md) (2026-12-02) |
| [MikroTik MCP Server](mcps/mikrotik-mcp) | SSH-based MCP server for managing MikroTik RouterOS devices, firewall, VLANs, DNS, DHCP, WireGuard, and multi-router fleets. | `MIT` | 366 | [`PASS_WITH_NOTES`](mcps/mikrotik-mcp/AUDIT.md) (2026-12-02) |
| [Hass-MCP (Home Assistant)](mcps/hass-mcp) | Home Assistant MCP server to query device states, control smart home entities, troubleshoot automations, inspect recorder statistics, and edit Lovelace dashboards. | `MIT` | 353 | [`PASS`](mcps/hass-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-osint-global-intelligence"></a>
#### 🛰️ OSINT & Global Intelligence (2)

_Open-source intelligence (OSINT), geopolitical risk monitoring, defense/aviation/maritime tracking, disaster alerts, and multi-domain situational awareness._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [World Intelligence MCP Server](mcps/world-intel-mcp) | 160-tool real-time global OSINT MCP server covering markets, geopolitics, military flights, maritime, disasters, and cyber threats. | `MIT` | 1,094 | [`PASS_WITH_NOTES`](mcps/world-intel-mcp/AUDIT.md) (2026-12-02) |
| [Darknet Threat Intelligence MCP Server](mcps/darknet-mcp-server) | 66-tool MCP server aggregating breach, ransomware, malware, blockchain, exploit, and Tor .onion threat intelligence sources. | `MIT` | 552 | [`PASS_WITH_NOTES`](mcps/darknet-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-cms-website-management"></a>
#### 🧱 CMS & Website Builders (1)

_WordPress, Elementor, headless CMS, visual page builders, and website content, plugin, and theme administration._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [EMCP Tools (Elementor & WordPress MCP)](mcps/elementor-mcp) | WordPress plugin and stdio-to-HTTP MCP proxy exposing 249+ free (606 with Pro) Elementor, page-builder, WooCommerce, content, and site-admin tools with capability checks. | `GPL-family` | 774 | [`PASS_WITH_NOTES`](mcps/elementor-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-3d-modeling-cad"></a>
#### 📏 3D Modeling & CAD (4)

_2D/3D computer-aided design (CAD), parametric modeling, AutoCAD/GstarCAD/ZWCAD automation, and technical drawing workflows._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [CAD-MCP Server](mcps/cad-mcp) | Windows FastMCP server (v2.0.0) automating AutoCAD, GstarCAD, and ZWCAD via COM with 35 drawing, layer, block, query, screenshot, and command-passthrough tools. | `MIT` | 753 | [`PASS_WITH_NOTES`](mcps/cad-mcp/AUDIT.md) (2026-12-02) |
| [SolidPilot SolidWorks MCP Server](mcps/mcp-server-solidworks) | MCP server bridging AI agents and SolidWorks COM API via Feature Graph IR for CAD modeling, assemblies, and 2D drawings. | `GPL-family` | 550 | [`PASS_WITH_NOTES`](mcps/mcp-server-solidworks/AUDIT.md) (2026-12-02) |
| [MCP Server for Revit](mcps/mcp-servers-for-revit) | MCP server and C# Revit add-in bridge enabling AI assistants to inspect, create, modify, and analyze BIM elements in Autodesk Revit 2020-2026. | `MIT` | 480 | [`PASS`](mcps/mcp-servers-for-revit/AUDIT.md) (2026-12-02) |
| [AutoCAD MCP Pro](mcps/autocad-mcp) | Dual-engine AutoCAD MCP server supporting live Windows COM and headless ezdxf DWG/DXF workflows. | `MIT` | 435 | [`PASS_WITH_NOTES`](mcps/autocad-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-crm-sales-ops"></a>
#### 🤝 CRM & Sales Operations (2)

_Customer relationship management (CRM), sales pipelines, leads, contacts, accounts, invoicing, and outbound campaign operations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [NextCRM MCP Server](mcps/nextcrm-app-mcp) | Self-hosted Next.js/PostgreSQL CRM (v0.49.1) with a built-in Streamable HTTP MCP server (/api/mcp/mcp) exposing scoped CRM, project, campaign, and report tools. | `MIT` | 749 | [`PASS_WITH_NOTES`](mcps/nextcrm-app-mcp/AUDIT.md) (2026-12-02) |
| [Odoo ERP MCP Server](mcps/mcp-server-odoo) | MCP server for Odoo ERP enabling record search, CRUD, server-side aggregation, attachments, and workflow actions. | `MPL-2.0` | 423 | [`PASS`](mcps/mcp-server-odoo/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-health-fitness-tracking"></a>
#### ❤️ Health, Fitness & Biometrics (1)

_Personal health metrics, Apple Health/wearable exports, sleep, workout, nutrition, and biometric analytics tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Apple Health MCP Server](mcps/apple-health-mcp) | Local-first Apple Health MCP server powered by DuckDB to query sleep, workouts, activity, and heart rate from CSV exports via read-only SQL. | `MIT` | 580 | [`PASS`](mcps/apple-health-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-secops-threat-intelligence"></a>
#### 🚨 SecOps & Threat Intelligence (1)

_Security operations centers (SIEM/SOAR), cloud security posture management, alert triage, and cyber threat intelligence integrations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Security MCP Servers](mcps/mcp-security) | Official Google Security MCP servers for Chronicle SecOps, SOAR, Google Threat Intelligence (GTI), and Security Command Center. | `Apache-2.0` | 551 | [`PASS_WITH_NOTES`](mcps/mcp-security/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-code-search-intelligence"></a>
#### 🔦 Code Search & Intelligence (2)

_Semantic code search, AST structural code querying, symbol dependency graphs, and codebase intelligence tools for developers and AI agents._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Semble MCP Server](mcps/semble) | Local-first hybrid semantic and lexical code search MCP server powered by tree-sitter and CPU Model2Vec embeddings. | `MIT` | 6,530 | [`PASS_WITH_NOTES`](mcps/semble/AUDIT.md) (2026-12-07) |
| [Ace-Mcp-Node Codebase Search MCP](mcps/ace-mcp-node) | MCP server for incremental codebase indexing and semantic code search with cross-platform Windows, Unix, and WSL path normalization plus an optional local Web management UI. | `NOASSERTION` | 360 | [`PASS_WITH_NOTES`](mcps/ace-mcp-node/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-maps-geospatial"></a>
#### 🗺️ Maps & Geospatial (1)

_Geocoding, place search, routing, elevation, timezone, air quality, and geospatial location services._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Google Maps MCP Server](mcps/mcp-google-map) | MCP server and CLI exposing 18 Google Maps tools for place search, geocoding, routing, weather, air quality, and local SEO. | `MIT` | 506 | [`PASS`](mcps/mcp-google-map/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-industrial-automation-plc"></a>
#### 🏭 Industrial Automation & PLC (1)

_Industrial automation, PLC/SCADA programming, HMI engineering, and fieldbus/OPC UA control tools such as Siemens TIA Portal._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [TIA Portal Openness MCP Server](mcps/tia-portal-openness-mcp) | Windows MCP server and CLI driving Siemens TIA Portal V20/V21 (STEP 7, WinCC Unified) for PLC/HMI project generation, compilation, diagnostics, and read-only monitoring. | `MIT` | 465 | [`PASS_WITH_NOTES`](mcps/tia-portal-openness-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-accounting-bookkeeping"></a>
#### 🧾 Accounting & Bookkeeping (2)

_Accounting, bookkeeping, invoicing, expense tracking, general ledger, and financial reporting integrations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [QuickBooks Online MCP Server](mcps/quickbooks-online-mcp-server) | MCP server for QuickBooks Online with 145 tools covering CRUD across 29 accounting entities, 11 financial reports, and OAuth 2.0. | `Apache-2.0` | 463 | [`PASS_WITH_NOTES`](mcps/quickbooks-online-mcp-server/AUDIT.md) (2026-12-02) |
| [Xero MCP Server](mcps/xero-mcp-server) | Official Xero MCP server for managing accounting contacts, chart of accounts, invoices, payments, bank transactions, and payroll via OAuth2. | `MIT` | 398 | [`PASS`](mcps/xero-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-personal-finance-budgeting"></a>
#### 💰 Personal Finance & Budgeting (1)

_Personal banking, household budgeting, expense tracking, net worth, and personal wealth management tools._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Monarch Money MCP Server](mcps/monarch-mcp-server) | MCP server for Monarch Money personal finance: accounts, transactions, budgets, and net worth. | `MIT` | 438 | [`PASS_WITH_NOTES`](mcps/monarch-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-sms-phone-verification"></a>
#### 📲 SMS & Phone Verification (1)

_Virtual phone number rental, SMS OTP verification code retrieval, and two-factor authentication utilities._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [SV Number MCP Server](mcps/sv-number-mcp-server) | MCP server for renting virtual SMS verification numbers across 200+ countries and local TOTP. | `MIT` | 428 | [`PASS_WITH_NOTES`](mcps/sv-number-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-desktop-gui-automation"></a>
#### 🖱️ Desktop & GUI Automation (5)

_OS-level computer use, screen capture, accessibility tree inspection, OCR, and mouse/keyboard GUI automation across desktop applications._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Computer Use MCP Server](mcps/computer-use-mcp) | MCP server enabling AI agents to control a desktop via screenshots, mouse actions, and keyboard input using nut.js. | `MIT` | 411 | [`PASS_WITH_NOTES`](mcps/computer-use-mcp/AUDIT.md) (2026-12-02) |
| [Clawd Cursor MCP Server](mcps/clawdcursor-mcp) | Cross-OS desktop control MCP server prioritizing accessibility trees, OCR, and browser CDP before screenshots. | `MIT` | 409 | [`PASS_WITH_NOTES`](mcps/clawdcursor-mcp/AUDIT.md) (2026-12-02) |
| [mcp-server-macos-use](mcps/mcp-server-macos-use) | Native Swift MCP server for macOS GUI automation via Accessibility APIs, supporting app launch, clicks, typing, and scrolling. | `NOASSERTION` | 361 | [`PASS_WITH_NOTES`](mcps/mcp-server-macos-use/AUDIT.md) (2026-12-02) |
| [Apple Shortcuts MCP Server](mcps/mcp-server-apple-shortcuts) | macOS MCP server for listing and executing Apple Shortcuts automations by name with optional input parameters via the local shortcuts CLI. | `Apache-2.0` | 358 | [`PASS_WITH_NOTES`](mcps/mcp-server-apple-shortcuts/AUDIT.md) (2026-12-02) |
| [Nuphus MCP](mcps/nuphus-mcp) | Rust stdio MCP server for computer use with 45 tools covering desktop windows, mouse/keyboard, UIA/AX accessibility, local OCR, BYOK vision, and Chrome CDP automation. | `MIT` | 338 | [`PASS_WITH_NOTES`](mcps/nuphus-mcp/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-ide-code-editor"></a>
#### 💻 IDE & Code Editor Integration (2)

_IDE extensions and code editor integrations exposing workspace diagnostics, AST/LSP symbols, refactoring, and editor automation._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [VS Code MCP Server](mcps/vscode-mcp-server) | VS Code extension exposing workspace file operations, code editing, diagnostics, symbol search, and integrated terminal commands over Streamable HTTP MCP. | `MIT` | 396 | [`PASS_WITH_NOTES`](mcps/vscode-mcp-server/AUDIT.md) (2026-12-02) |
| [Neovim MCP Server](mcps/mcp-neovim-server) | MCP server connecting LLMs to Neovim via socket for buffer editing, regex search/replace, tabs, and Vim commands. | `MIT` | 324 | [`PASS_WITH_NOTES`](mcps/mcp-neovim-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-blockchain-web3"></a>
#### ⛓️ Blockchain & Web3 (1)

_EVM and multi-chain RPC querying, smart contract ABI interaction, token/NFT transfers, and on-chain wallet operations._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [EVM MCP Server](mcps/evm-mcp-server) | MCP server for 60+ EVM blockchains supporting RPC queries, ENS resolution, Etherscan ABI lookup, contract calls, and signing. | `MIT` | 381 | [`PASS_WITH_NOTES`](mcps/evm-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-api-integration-testing"></a>
#### 🧪 API Integration & Testing (1)

_API collection management, OpenAPI/REST/GraphQL request execution, contract validation, and automated API integration testing._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Postman MCP Server](mcps/postman-mcp-server) | Official Postman MCP server connecting AI agents to Postman workspaces, collections, environments, OpenAPI specs, and API test execution. | `Apache-2.0` | 336 | [`PASS_WITH_NOTES`](mcps/postman-mcp-server/AUDIT.md) (2026-12-02) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-library-docs-context"></a>
#### 📖 Library Docs & Code Context (1)

_Version-specific library documentation lookup, API references, upgrade guides, and framework source context for coding agents._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Context7 MCP](mcps/context7-mcp) | Official Upstash Context7 MCP server delivering up-to-date, version-specific documentation, code examples, and optional library source search directly into coding agent context. | `MIT` | 65,847 | [`PASS`](mcps/context7-mcp/AUDIT.md) (2026-12-04) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-diagramming-technical-visuals"></a>
#### 📐 Technical Diagramming & Visuals (1)

_Architecture diagrams, draw.io/SVG schematics, UML, ERDs, flowcharts, sequence diagrams, and infrastructure visualization._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [MCP Mermaid](mcps/mcp-mermaid) | Local Mermaid diagram validation and rendering MCP server powered by mermaid-isomorphic and Playwright, supporting base64 PNG, SVG, handDrawn look, file export, and optional mermaid.ink URL encoding. | `MIT` | 655 | [`PASS_WITH_NOTES`](mcps/mcp-mermaid/AUDIT.md) (2026-12-09) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-project-scheduling-roadmaps"></a>
#### 📅 Project Scheduling & Gantt Roadmaps (1)

_Gantt timelines, Critical Path Method (CPM) analysis, schedule health auditing (DCMA-14), dependency cascading, and project roadmap management._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Jantt MCP](mcps/jantt-mcp) | Official deterministic MCP server for Jantt Gantt timelines: critical path calculation, dependency cascading, DCMA-14 schedule health audits, plan diffs, and CSV export. | `MIT` | 6,236 | [`PASS`](mcps/jantt-mcp/AUDIT.md) (2026-12-08) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-video-analysis-perception"></a>
#### 👁️ Video Analysis & Perception (1)

_Video frame extraction, scene/silence analysis, YouTube subtitle parsing, and multimodal audio-visual comprehension for AI agents._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Claude Video Vision](mcps/claude-video-vision) | MCP server enabling AI agents to watch and analyze local videos and YouTube URLs via adaptive ffmpeg frame extraction, scene/silence analysis, and Whisper/Gemini audio transcription. | `MIT` | 1,568 | [`PASS_WITH_NOTES`](mcps/claude-video-vision/AUDIT.md) (2026-12-08) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-3d-graphics-rendering"></a>
#### 🧊 3D Graphics, DCC & Rendering (1)

_Digital content creation (DCC) 3D modeling, Blender automation, PBR materials, UV unwrapping, animation, and photorealistic rendering._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Rust Blender MCP](mcps/rust-blender-mcp) | High-performance Rust MCP server for Blender 4.2+ with 21 typed 3D modeling, shading, UV, animation, Poly Haven asset, and rendering tools, transactional undo/rollback, and guarded Python execution. | `Apache-2.0` | 1,018 | [`PASS_WITH_NOTES`](mcps/rust-blender-mcp/AUDIT.md) (2026-12-09) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<a id="mcps-spatial-3d-robotics"></a>
#### 🦾 Spatial 3D Reconstruction & Robotics (1)

_3D SLAM and Gaussian-splat scene reconstruction from video, spatial measurement, navigation planning, and robotics simulation or training exports (LeRobot, Isaac Sim, MuJoCo)._

| Name | Summary | License | Stars | Audit |
| --- | --- | --- | ---: | --- |
| [Open Reality 3D & Robotics MCP Server](mcps/openreality-mcp) | Turn phone video into AI-queryable 3D SLAM/splat scenes for spatial measurement, path planning, scene agents, and LeRobot/Isaac/MuJoCo robotics exports. | `BSD-2-Clause` | 702 | [`PASS_WITH_NOTES`](mcps/openreality-mcp/AUDIT.md) (2026-12-12) |

[↑ Back to MCP Servers Index](#catalog-mcps)

<details>
<summary>More registered fine-grained sub-categories ready for curation (13) — click to view or recommend</summary>

New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).

- 🧩 **Agent Skill Authoring** (`agent-skill-authoring`) — Authoring, structuring, discovery optimization, and behavioral testing of AI agent skills.
- ✨ **Prompt Engineering & Evals** (`prompt-engineering-evals`) — Authoring, benchmarking, evaluation harnesses, and trigger/prompt optimization for AI agents and skills.
- 🎯 **Product Management & Strategy** (`product-management`) — Product strategy, PRDs, OKRs, JTBD discovery, backlog specification, and product lifecycle execution.
- ⌨️ **CLI & Terminal Tooling** (`cli-terminal-tooling`) — CLI frameworks, terminal UI, argument parsing, shell completions, and command-line application development.
- 🏷️ **Product Positioning, Branding & Launch** (`product-marketing-launch`) — User feedback research, product positioning, naming and rebranding, pricing strategy, landing pages, and app store launch workflows.
- 🎒 **Career & Education Advising** (`career-education-advising`) — Academic major selection, college admissions, graduate planning, and pragmatic career decision advising.
- ✍️ **Creative Writing & Fiction** (`creative-writing-fiction`) — Web novel and creative fiction writing, prose polishing, plot/character tracking, and narrative structure analysis.
- 🧭 **Product Management & Discovery** (`product-management-discovery`) — Product discovery, Lean UX, hypothesis testing, risk assessment, competitive battle cards, and validation experiments.
- 💼 **Business Strategy & Operations** (`business-strategy-ops`) — Business planning, day-one operations, SOPs, supplier sourcing, pricing strategy, and unit-economics synthesis.
- 🔗 **Workflow Automation & iPaaS** (`workflow-automation`) — No-code and low-code workflow automation platforms, iPaaS connectors, triggers, and automated task pipelines.
- 🔑 **Secrets & Password Management** (`secrets-password-management`) — Password managers, encrypted vaults, secrets lifecycle management, TOTP/credential retrieval, and organization access administration.
- 📖 **Book & Long-Form Translation** (`book-document-translation`) — Full-book and long-document translation pipelines (PDF/EPUB/DOCX/Markdown) with chunking, glossary consistency, and bilingual e-book publishing.
- 🪞 **Mental Models & Cognitive Distillation** (`mental-models-perspectives`) — Distilling mental models, decision heuristics, action playbooks, and verifiable persona perspectives from primary sources.

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## Fine-Grained Taxonomy & Automatic Sync

1. **Top Level**: `Agent Skills` (`skills/`) vs. `MCP Servers` (`mcps/`).
2. **Fine-Grained Sub-Domains**: Defined centrally in [`catalog/categories.json`](catalog/categories.json) with four-language labels (`en`, `zh-CN`, `ja`, `ko`). Generic catch-all buckets (`other`, `misc`, `general`) are blocked by `scripts/validate_repo.py`.
3. **Automatic Sync Across All 4 Languages**: Running `python -X utf8 scripts/validate_repo.py --sync-index` updates live count badges, [`catalog/index.json`](catalog/index.json), and all four localized READMEs (`README.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) automatically on every daily curation PR.

---

<a id="how-to-use"></a>
## Quick Start

### Use an Agent Skill

Clone this repository or download a specific `skills/<slug>/` folder and copy it into your agent's skills directory (for example, `~/.agents/skills/<slug>/` or `.claude/skills/<slug>/`). Check `AUDIT.md` first for any optional scripts or caveats.

### Connect an MCP Server

Open `mcps/<slug>/README.md`, copy the version-pinned configuration from `mcps/<slug>/mcp.json` into your MCP client (Antigravity, Claude Desktop, Cursor, VS Code, Windsurf, etc.), and replace placeholder environment variables with your own credentials.

---

<a id="contribute"></a>
## Community Contributions & Governance

- **Public & Free to Use**: Clone, download, and use freely under the repository [MIT License](LICENSE) and each vendored Skill's upstream license.
- **Recommend a Skill or MCP**: Open a [Recommendation Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).
- **Report a Security Concern**: Open a [Security Report Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml). See [SECURITY.md](SECURITY.md) & [`catalog/rejected.json`](catalog/rejected.json) for blocked entries.
- **Submit a Pull Request**: See [CONTRIBUTING.md](CONTRIBUTING.md). All PRs are scanned before maintainer review and merge (`@K-3-LT`, `@aikevan`).

## Local Verification Tooling

```bash
# Sync live badges, catalog/index.json, and all 4 multilingual READMEs
python -X utf8 scripts/validate_repo.py --sync-index

# Strict verification (schema, fine-grained categories, licenses, SHA-256, static security, README drift)
python -X utf8 scripts/validate_repo.py

# Run static security preflight against a local candidate directory
python -X utf8 scripts/security_preflight.py /path/to/candidate

# Discover high-rated candidate Skills & MCP servers not yet cataloged
python -X utf8 scripts/discover_candidates.py --limit 10
```
