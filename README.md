# IteraCompute Agent Skills & MCP Hub

🌐 **English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

A public, security-audited directory of high-rated **AI Agent Skills** and **Model Context Protocol (MCP) servers**, curated daily by [IteraCompute](https://github.com/IteraCompute).

<!-- CATALOG:STATS:START -->
**Live Catalog**: `118` Audited Skills · `2` Audited MCP Servers · `24` Active Sub-Categories (`28` Registered Domains)
<!-- CATALOG:STATS:END -->

> **Security-First Guarantee**: Every Skill and MCP server is scanned both deterministically (`scripts/security_preflight.py`) and line-by-line by an AI security auditor at a **pinned upstream commit/version**, and merged into `main` only after human maintainer review. No entry enters without a dated `AUDIT.md` and `SOURCE.json`.

**Quick Navigation**: [Agent Skills](#catalog-skills) · [MCP Servers](#catalog-mcps) · [Taxonomy & Auto-Categorization](#taxonomy) · [How to Use](#how-to-use) · [Contribute](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills (By Domain)

High-rated Skills with permissive open-source licenses (`MIT`, `Apache-2.0`, `BSD`, `ISC`, etc.) are audited file-by-file and **vendored directly** under `skills/<slug>/` with upstream attribution, `LICENSE`, per-file SHA-256 checksums, and `AUDIT.md` — ready to drop straight into your agent's skills folder.

<!-- CATALOG:SKILLS:START -->
**Sub-Categories (click to jump):**

- [🏗️ Architecture & Planning (`5`)](#skills-architecture-planning) — Brainstorming, system design, technical specs, and structured task planning.
- [🐛 Debugging & Testing (`5`)](#skills-debugging-testing) — Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification.
- [🔍 Code Review & Refactoring (`2`)](#skills-code-review-refactoring) — PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades.
- [🎨 Frontend & UI Engineering (`10`)](#skills-frontend-ui-design) — Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes.
- [🎬 Video Creation & Editing (`14`)](#skills-video-creation) — AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows.
- [🖼️ Image Generation & Visual Assets (`5`)](#skills-image-generation-design) — AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows.
- [📝 Documents, Office & Publishing (`7`)](#skills-document-writing-publishing) — PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing.
- [📊 Data Analysis & Visualization (`2`)](#skills-data-analysis-visualization) — Exploratory data analysis, BI dashboards, chart generation, and statistical reporting.
- [🗄️ Databases & Storage (`2`)](#skills-database-storage) — SQL/NoSQL databases, vector stores, object buckets, and cloud file drives.
- [☁️ DevOps & Cloud Infrastructure (`8`)](#skills-devops-cloud-infra) — Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling.
- [🌿 Git & Project Management (`2`)](#skills-git-project-management) — GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination.
- [🤖 AI/ML & Model Operations (`13`)](#skills-ai-ml-model-ops) — Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs.
- [work Agent Workflow & Orchestration (`1`)](#skills-agent-workflow-orchestration) — Skill-routing protocols, multi-harness tool mappings, and agent execution orchestration.
- [🧩 Agent Skill Authoring (`1`)](#skills-agent-skill-authoring) — Authoring, structuring, discovery optimization, and behavioral testing of AI agent skills.
- [🎓 Education & Learning Guides (`1`)](#skills-education-learning-guides) — Product onboarding, interactive tutorials, course recommendations, and learning resource discovery.
- [🧐 Critical Thinking & Verification (`1`)](#skills-critical-thinking-verification) — Fact-checking prompts, assumption probing, reasoning audits, and AI output discernment.
- [plug MCP Server Development (`1`)](#skills-mcp-server-development) — Design, SDK implementation, schema validation, and evaluation harnesses for Model Context Protocol (MCP) servers.
- [spar Prompt Engineering & Evals (`1`)](#skills-prompt-engineering-evals) — Authoring, benchmarking, evaluation harnesses, and trigger/prompt optimization for AI agents and skills.
- [smar Mobile App Development (`19`)](#skills-mobile-app-development) — iOS, Android, React Native, Expo, and cross-platform mobile application engineering and performance.
- [book Academic Research & Papers (`1`)](#skills-academic-research-papers) — Academic paper lookup, arXiv/PDF/Markdown reading, citation metadata, and research literature workflows.
- [acti Monitoring & Observability (`1`)](#skills-monitoring-observability) — Application performance monitoring, telemetry instrumentation, metrics querying, error tracking, and distributed tracing.
- [cred Payments & E-Commerce (`16`)](#skills-payment-ecommerce) — Payment processing, billing, checkout, marketplace payouts, KYC onboarding, and e-commerce revenue workflows.

<a id="skills-architecture-planning"></a>
#### 🏗️ Architecture & Planning (5)

_Brainstorming, system design, technical specs, and structured task planning._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Dispatching Parallel Agents](skills/dispatching-parallel-agents) | Workflow guide for splitting 2+ independent tasks without shared state into focused, isolated subagent prompts executed concurrently. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/dispatching-parallel-agents` |
| [Executing Plans](skills/executing-plans) | Inline plan execution workflow with task-start and task-done scripts for TDD verification, ledger tracking, and whole-branch final review. | `MIT` | 330,792 | `PASS_WITH_NOTES` (2026-12-02) | `skills/executing-plans` |
| [Subagent-Driven Development](skills/subagent-driven-development) | Execute multi-task implementation plans via isolated implementer subagents, per-task spec and quality review gates, bounded fix loops, and a final branch review. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/subagent-driven-development` |
| [Writing Plans](skills/writing-plans) | Author structured, bite-sized implementation plans with exact file paths, interfaces, TDD verification steps, self-review checks, and execution handoff. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-plans` |
| [Superpowers Brainstorming](skills/brainstorming) | Structured pre-implementation design & brainstorming workflow with optional local browser visual companion. | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 Debugging & Testing (5)

_Root-cause investigation, test-driven workflows, flaky-test bisection, and QA verification._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Diagnosing Superpowers](skills/diagnosing-superpowers) | Evidence-based session diagnostic skill that investigates agent transcripts, drafts bug reports, and builds redacted diagnostic bundles with explicit human approval. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/diagnosing-superpowers` |
| [Test-Driven Development](skills/test-driven-development) | Enforce strict Red-Green-Refactor test-driven development with failing-test-first gates, real-behavior assertions, and mutation checks before shipping code. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/test-driven-development` |
| [Verification Before Completion](skills/verification-before-completion) | Require fresh verification command execution and full output inspection before claiming any task, test, build, or bugfix is complete or passing. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/verification-before-completion` |
| [Superpowers Systematic Debugging](skills/systematic-debugging) | Four-phase root-cause debugging methodology with stack tracing, defense-in-depth, condition-based waiting, and test-polluter bisection. | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
| [Webapp Testing (Playwright)](skills/webapp-testing) | Test and debug local web applications with Playwright, managing dev server lifecycles, DOM inspection, screenshots, and console log capture. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/webapp-testing` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 Code Review & Refactoring (2)

_PR auditing, static refactoring patterns, performance profiling, and maintainability upgrades._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Receiving Code Review](skills/receiving-code-review) | Technical code review reception guide enforcing codebase verification, YAGNI checks, and reasoned pushback instead of blind compliance. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/receiving-code-review` |
| [Requesting Code Review](skills/requesting-code-review) | Skill and read-only reviewer prompt template for dispatching subagents to audit Git diff ranges against specs and quality standards. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/requesting-code-review` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 Frontend & UI Engineering (10)

_Web/mobile UI systems, CSS layout, accessibility, design tokens, and interactive prototypes._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Frontend Design](skills/frontend-design) | Opinionated visual design guidance for building distinctive web UIs with intentional palette, typography, layout planning, and concise UX copywriting. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/frontend-design` |
| [Theme Factory](skills/theme-factory) | Apply 10 curated color palette and typography themes—or generate custom themes—to consistently style slide decks, documents, and HTML artifacts. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/theme-factory` |
| [Web Artifacts Builder](skills/web-artifacts-builder) | Scaffold and bundle multi-component React, TypeScript, Tailwind CSS, and shadcn/ui web apps into self-contained single-file HTML artifacts. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/web-artifacts-builder` |
| [React Composition Patterns](skills/composition-patterns) | React component composition patterns for scalable APIs, compound components, context state decoupling, and React 19. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/composition-patterns` |
| [Vercel React Best Practices](skills/react-best-practices) | Vercel Engineering performance guide with 70 React and Next.js rules covering waterfalls, bundles, SSR/RSC, and rendering. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-best-practices` |
| [React View Transitions](skills/react-view-transitions) | Guide for implementing React View Transition API animations (`<ViewTransition>`, `addTransitionType`, CSS recipes, and Next.js integration). | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/react-view-transitions` |
| [Web Design Guidelines](skills/web-design-guidelines) | Review UI code for compliance with bundled Vercel Web Interface Guidelines covering accessibility, focus, forms, motion, performance, and i18n. | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/web-design-guidelines` |
| [Hugging Face Gradio](skills/huggingface-gradio) | Build interactive Python web UIs, ML demos, custom HTML components, workflows, and Gradio MCP servers using core Interface, Blocks, and ChatInterface APIs. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-gradio` |
| [Expo Design System](skills/expo-design-system) | Create and audit Expo app design systems with semantic tokens, typography ramps, reusable primitives, and native anti-pattern checks. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-design-system` |
| [Expo Native UI](skills/expo-native-ui) | Design native-feeling Expo screens following Apple HIG and Material 3 with semantic colors, SF Symbols, media, storage, and visual effects. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-native-ui` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 Video Creation & Editing (14)

_AI video generation, storyboard scripting, FFmpeg editing, subtitles, and short-video workflows._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Remotion Best Practices](skills/remotion-best-practices) | Comprehensive Remotion skill router covering React video compositions, Studio previews, captions, maps, multimedia, SaaS rendering, and upgrades. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-best-practices` |
| [Remotion Captions](skills/remotion-captions) | Official Remotion skill for transcribing audio with Whisper WebGPU, importing SRT files, and displaying or animating editable captions. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-captions` |
| [Remotion Create](skills/remotion-create) | Official Remotion skill for scaffolding new video projects with create-video, opening Remotion Studio, and structuring compositions. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-create` |
| [Remotion Docs](skills/remotion-docs) | Official Remotion skill for searching current Remotion documentation via Algolia and fetching Markdown API references. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-docs` |
| [Remotion Elements](skills/remotion-elements) | Official Remotion skill for discovering, registering, and installing reusable video Element components into Remotion compositions. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-elements` |
| [Remotion Interactivity](skills/remotion-interactivity) | Official Remotion skill for authoring Studio-editable compositions using Interactive schemas, inline styles, keyframes, and timelines. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-interactivity` |
| [Remotion License](skills/remotion-license) | Official Remotion skill directing agents to authoritative Remotion licensing docs, FAQs, terms, and pricing resources. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-license` |
| [Remotion Maps](skills/remotion-maps) | Guidance and reusable components for creating deterministic 2D and 3D animated maps in Remotion videos using static plates, Mapbox, MapLibre, MapTiler, and CesiumJS. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-maps` |
| [Remotion Markup](skills/remotion-markup) | Best practices for writing deterministic Remotion React video markup, covering frame-driven animations, media components, visual effects, audio, fonts, and FFmpeg. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-markup` |
| [Remotion Multimedia](skills/remotion-multimedia) | Guidance for extracting audio duration, video duration, and video dimensions in browser, Node.js, and Bun Remotion workflows using the Mediabunny library. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-multimedia` |
| [Remotion Render](skills/remotion-render) | Instructions for rendering Remotion videos, image sequences, transparent ProRes/WebM outputs, and editable OpenTimelineIO (.otio) timelines for NLE handoff. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-render` |
| [Remotion SaaS](skills/remotion-saas) | Architecture guidance for building Remotion-powered web apps and video SaaS platforms using React frameworks, @remotion/player, Node.js SSR, and AWS Lambda. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-saas` |
| [Remotion Studio](skills/remotion-studio) | Workflow guidance for launching and verifying Remotion Studio previews in browser or IDE environments, including port and logging CLI flags. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-studio` |
| [Remotion Upgrade](skills/remotion-upgrade) | Upgrade Remotion, @remotion/* dependencies, aligned auxiliary packages, lockfiles, and local Remotion skills consistently. | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-upgrade` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ Image Generation & Visual Assets (5)

_AI image synthesis, SVG/diagram rendering, asset processing, and brand visual workflows._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Algorithmic Art (p5.js)](skills/algorithmic-art) | Creates seeded generative and algorithmic art in p5.js by pairing a computational aesthetic philosophy with a self-contained interactive HTML parameter viewer. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/algorithmic-art` |
| [Anthropic Brand Guidelines](skills/brand-guidelines) | Applies Anthropic's official color palette (#141413, #faf9f5, #d97757, #6a9bcc, #788c5d) and Poppins/Lora typography standards to documents and visual artifacts. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/brand-guidelines` |
| [Canvas Design](skills/canvas-design) | Crafts original museum-grade posters and static visual compositions in PNG/PDF using visual design philosophy and 81 bundled OFL font assets. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/canvas-design` |
| [Slack GIF Creator](skills/slack-gif-creator) | Build and optimize animated GIFs and custom emojis for Slack using Pillow frame composition, easing curves, color quantization, and validators. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/slack-gif-creator` |
| [Expo Mascot](skills/expo-mascot) | Design, rig, and animate customizable 2D mascots for Expo apps with concept sheets, transparent WebP assets, Rive outfits, and React Native integration. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-mascot` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 Documents, Office & Publishing (7)

_PDF/DOCX/PPTX/XLSX generation, technical writing, localization, and content publishing._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Doc Co-Authoring Workflow](skills/doc-coauthoring) | Structured 3-stage workflow guiding users through context gathering, iterative section drafting, and fresh-reader testing for technical specs, PRDs, and proposals. | `NOASSERTION` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/doc-coauthoring` |
| [DOCX Document Toolkit](skills/docx) | Create, edit, redline, comment, and validate Word (.docx/.dotx) documents with OOXML XSD checks, tracked-change verification, and LibreOffice rendering. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/docx` |
| [Internal Communications](skills/internal-comms) | Templates and guidelines for drafting company internal communications including 3P status updates, newsletters, leadership FAQs, and general announcements. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/internal-comms` |
| [PDF Processing & Forms](skills/pdf) | Comprehensive PDF toolkit for text/table extraction, merging, splitting, OCR, creation, and fillable or annotated PDF form filling via Python and CLI tools. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pdf` |
| [PPTX Presentation Builder & Editor](skills/pptx) | Create, edit, validate, and extract content from PowerPoint (.pptx/.potx) slide decks via pptxgenjs, OOXML scripts, and LibreOffice rendering. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pptx` |
| [XLSX Spreadsheet Creation & Editing](skills/xlsx) | Create, edit, format, and recalculate .xlsx/.xlsm/.csv spreadsheets using openpyxl, pandas, and LibreOffice formula verification. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/xlsx` |
| [Writing Guidelines](skills/writing-guidelines) | Review documentation and prose for Writing Guidelines compliance by fetching rules from Vercel's writing-guidelines repository. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/writing-guidelines` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 Data Analysis & Visualization (2)

_Exploratory data analysis, BI dashboards, chart generation, and statistical reporting._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Stripe BFCM Dashboard](skills/stripe-bfcm-dashboard) | Build a 2026 BFCM payments, customer, and recurring revenue dashboard via Stripe MCP Analytics and Query Runs APIs. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-bfcm-dashboard` |
| [Stripe BFCM Analytics Dashboard](skills/stripe-stripe-bfcm-dashboard) | Builds a Black Friday/Cyber Monday payments, customer, and MRR analytics dashboard from a connected Stripe MCP account as an artifact or HTML file. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-bfcm-dashboard` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ Databases & Storage (2)

_SQL/NoSQL databases, vector stores, object buckets, and cloud file drives._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Supabase](skills/supabase) | Official Supabase skill covering Postgres, Auth, RLS security, Edge Functions, Storage, CLI workflows, schema migrations, and MCP troubleshooting. | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase` |
| [Supabase Postgres Best Practices](skills/supabase-postgres-best-practices) | Comprehensive PostgreSQL performance and security guide from Supabase covering indexing, connection pooling, RLS, schema design, locking, and EXPLAIN. | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase-postgres-best-practices` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ DevOps & Cloud Infrastructure (8)

_Containers, Kubernetes, edge/cloud platforms, observability, and deployment tooling._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Deploy to Vercel](skills/deploy-to-vercel) | Deploy web apps and sites to Vercel using git integration, Vercel CLI, or temporary no-auth preview deployments. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/deploy-to-vercel` |
| [Vercel CLI with Tokens](skills/vercel-cli-with-tokens) | Deploy and manage Vercel projects, environment variables, domains, and logs via Vercel CLI using token-based `VERCEL_TOKEN` authentication. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-cli-with-tokens` |
| [Vercel Optimize](skills/vercel-optimize) | Observability-first cost and performance audit for Vercel apps (Next.js, SvelteKit, Nuxt, Astro) using Vercel CLI metrics and static scanners. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-optimize` |
| [HF Cloud AWS Context Discovery](skills/hf-cloud-aws-context-discovery) | Discover active local AWS profile, region, account ID, caller ARN, and SSO role constraints before running AWS or SageMaker tasks. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-cloud-aws-context-discovery` |
| [SageMaker Python Environment Setup](skills/hf-cloud-python-env-setup) | Set up an isolated Python 3.10-3.12 virtualenv with uv or venv and latest boto3/awscli for AWS SageMaker workflows. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-python-env-setup` |
| [SageMaker IAM Preflight](skills/hf-cloud-sagemaker-iam-preflight) | Discover, rank, and validate existing AWS SageMaker execution roles or create a least-privilege role before deployment. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-iam-preflight` |
| [EAS Hosting](skills/eas-hosting) | Deploy Expo websites and Expo Router +api.ts routes to EAS Hosting (Cloudflare Workers) with secrets and custom domains. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-hosting` |
| [EAS Workflows](skills/eas-workflows) | Write, edit, and validate EAS CI/CD workflow YAML files for Expo projects using official workflow schemas and syntax docs. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-workflows` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 Git & Project Management (2)

_GitHub/GitLab workflows, issue trackers, sprint boards, and release coordination._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Finishing a Development Branch](skills/finishing-a-development-branch) | Structured Git branch completion workflow that verifies tests, detects worktree state, and safely handles merge, PR creation, or cleanup. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/finishing-a-development-branch` |
| [Using Git Worktrees](skills/using-git-worktrees) | Set up isolated development workspaces by detecting existing worktrees or submodules, using native worktree tools or git worktree fallback, and verifying baseline tests. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-git-worktrees` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI/ML & Model Operations (13)

_Model hubs, dataset pipelines, fine-tuning, evaluation benchmarks, and inference APIs._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [SageMaker Deployment Planner](skills/hf-cloud-sagemaker-deployment-planner) | Plan Amazon SageMaker model deployments by selecting real-time, scale-to-zero, or async pathways and checking GPU quotas. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-deployment-planner` |
| [SageMaker Production Defaults](skills/hf-cloud-sagemaker-production-defaults) | Deploy real-time, scale-to-zero, or async SageMaker endpoints with autoscaling, CloudWatch alarms, BOM-safe invocation, and teardown. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-production-defaults` |
| [SageMaker Serving Image Selection](skills/hf-cloud-serving-image-selection) | Select HuggingFace or AWS Deep Learning Container URIs, CUDA AMIs, and serving configs for SageMaker LLM, embedding, and reranker deployments. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-serving-image-selection` |
| [Hugging Face VRAM Estimator (hf-mem)](skills/hf-mem) | Estimate GPU VRAM requirements and multi-GPU fit for Hugging Face models across Safetensors, GGUF, and ONNX without downloading weights. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-mem` |
| [Hugging Face Best Model Finder](skills/huggingface-best) | Find and compare top Hugging Face models for any task using official benchmark leaderboards, parameter counts, licenses, and local device memory budgets. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-best` |
| [Hugging Face Datasets](skills/huggingface-datasets) | Explore, search, filter, and paginate Hugging Face datasets via the Dataset Viewer API, discover Parquet shards, and upload datasets or agent traces. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-datasets` |
| [Hugging Face LoRA Space Builder](skills/huggingface-lora-space-builder) | Design, build, publish, and smoke-test tailored ZeroGPU Gradio Spaces for Hugging Face LoRA models across image and video diffusion pipelines. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-lora-space-builder` |
| [Hugging Face Spaces](skills/huggingface-spaces) | Create, configure, deploy, and debug Gradio, Docker, and Static apps on Hugging Face Spaces with ZeroGPU, persistent buckets, and Inference Providers. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-spaces` |
| [Hugging Face Trackio](skills/huggingface-trackio) | Track and visualize ML training metrics, fire diagnostic alerts, and sync dashboards to Hugging Face Spaces via Trackio Python API and CLI. | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-trackio` |
| [Hugging Face Vision Trainer](skills/huggingface-vision-trainer) | Train and fine-tune object detection, image classification, and SAM/SAM2 segmentation models on Hugging Face Jobs cloud GPUs using Transformers. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-vision-trainer` |
| [Hugging Face ZeroGPU](skills/huggingface-zerogpu) | Best practices for Gradio ML demos on Hugging Face Spaces ZeroGPU, covering @spaces.GPU, quotas, pickle isolation, concurrency, and CUDA wheels. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-zerogpu` |
| [Transformers.js](skills/transformers-js) | Run NLP, vision, audio, and multimodal ML models directly in JavaScript/TypeScript across browsers and Node.js/Bun/Deno via WebGPU or WASM. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/transformers-js` |
| [TRL Training](skills/trl-training) | Post-train LLMs with Hugging Face TRL using SFT, DPO, GRPO, KTO, reward modeling, and vLLM-accelerated RL workflows via Python API or CLI. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/trl-training` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### work Agent Workflow & Orchestration (1)

_Skill-routing protocols, multi-harness tool mappings, and agent execution orchestration._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Using Superpowers](skills/using-superpowers) | Establish skill-first agent workflow routing and priority rules before responding, with tool mappings across Claude Code, Codex, Gemini CLI, Antigravity, Hermes, Muse, and Pi. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-superpowers` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent Skill Authoring (1)

_Authoring, structuring, discovery optimization, and behavioral testing of AI agent skills._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers Writing Skills](skills/writing-skills) | Test-driven methodology for authoring, structuring, optimizing discovery, and subagent-testing AI agent skills, with an optional Graphviz flowchart renderer. | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-skills` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 Education & Learning Guides (1)

_Product onboarding, interactive tutorials, course recommendations, and learning resource discovery._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Claude Academy Guide](skills/academy-guide) | Recommends official Claude Academy courses, tutorials, and use cases from Anthropic's live catalog when users ask how to learn or use Claude products. | `Apache-2.0` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/academy-guide` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 Critical Thinking & Verification (1)

_Fact-checking prompts, assumption probing, reasoning audits, and AI output discernment._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Discernment Nudge](skills/discernment-nudge) | Appends 2-3 targeted follow-up questions after substantive AI advice or analysis to help users verify facts, probe assumptions, and spot missing context. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/discernment-nudge` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### plug MCP Server Development (1)

_Design, SDK implementation, schema validation, and evaluation harnesses for Model Context Protocol (MCP) servers._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [MCP Server Builder](skills/mcp-builder) | End-to-end guide and evaluation harness for designing, implementing, and testing TypeScript or Python MCP servers with best-practice tool schemas. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/mcp-builder` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### spar Prompt Engineering & Evals (1)

_Authoring, benchmarking, evaluation harnesses, and trigger/prompt optimization for AI agents and skills._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Skill Creator & Eval Optimizer](skills/skill-creator) | Author, benchmark, and iteratively optimize Agent Skills with structured evals, blind comparison, HTML review viewer, and trigger tuning. | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/skill-creator` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### smar Mobile App Development (19)

_iOS, Android, React Native, Expo, and cross-platform mobile application engineering and performance._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [React Native & Expo Skills](skills/react-native-skills) | Best practices for React Native and Expo apps covering FlashList virtualization, Reanimated animations, navigation, and native UI. | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-native-skills` |
| [EAS App Stores](skills/eas-app-stores) | Build and submit iOS and Android apps with EAS to TestFlight, the App Store, or Google Play. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-app-stores` |
| [Expo Simulators (EAS Simulator)](skills/eas-simulator) | Run and automate Expo apps on remote cloud iOS simulators and Android emulators with browser previews and live Fast Refresh. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-simulator` |
| [EAS Update](skills/eas-update) | Configure, publish, test, and debug over-the-air JavaScript and asset updates using expo-updates and EAS CLI. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-update` |
| [EAS Update Insights](skills/eas-update-insights) | Check published EAS Update health including crash rates, install counts, unique users, payload size, and embedded-vs-OTA channel split. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-update-insights` |
| [Expo Animation](skills/expo-animation) | Build UI-thread animations, gestures, sheets, transitions, and haptics in Expo and React Native apps using Reanimated and Gesture Handler. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-animation` |
| [Expo App Clip](skills/expo-app-clip) | Add an iOS App Clip target to an Expo app with associated domains, AASA hosting, Smart App Banner, and TestFlight submission. | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/expo-app-clip` |
| [Expo Brownfield](skills/expo-brownfield) | Integrate Expo and React Native into existing native iOS or Android apps via isolated AAR/XCFramework or integrated builds. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-brownfield` |
| [Expo Data Fetching](skills/expo-data-fetching) | Implement and debug Expo data fetching with fetch, React Query, SecureStore auth, offline NetInfo handling, cancellation, and Router loaders. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-data-fetching` |
| [Expo Dev Client](skills/expo-dev-client) | Configure, build, and distribute custom Expo development clients locally or via EAS Build and TestFlight for native device testing. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dev-client` |
| [Expo DOM Components](skills/expo-dom) | Run React web code and DOM-dependent libraries inside native WebViews on iOS/Android and as-is on web using Expo 'use dom' components. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dom` |
| [Expo Examples](skills/expo-examples) | Find, inspect, and adapt official expo/examples integration templates or scaffold new Expo apps using @expo/agent-cli. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-examples` |
| [Expo Module](skills/expo-module) | Build and scaffold Expo native modules, views, lifecycle hooks, autolinking configs, and config plugins in Swift, Kotlin, and TypeScript. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-module` |
| [Expo Overview](skills/expo-overview) | Entry-point router and shared setup rules for Expo and EAS tasks, detecting SDK versions and dispatching to specialized Expo skills. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-overview` |
| [Expo Project Structure](skills/expo-project-structure) | Recommended folder layout and file conventions for scaffolding new Expo Router apps, separating routes, screens, components, and server helpers. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-project-structure` |
| [Expo Router](skills/expo-router) | File-based navigation and routing guide for Expo Router, covering native stacks, NativeTabs, link previews, context menus, modals, and sheets. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-router` |
| [Expo UI](skills/expo-ui) | Build native SwiftUI and Jetpack Compose UIs with @expo/ui universal components, platform layers, and drop-in community replacements. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-ui` |
| [Expo Upgrade](skills/expo-upgrade) | Step-by-step playbook for upgrading Expo SDK versions, resolving peer dependencies, and migrating away from deprecated packages. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-upgrade` |
| [Expo Web to Native](skills/expo-web-to-native) | End-to-end strangler-fig playbook to migrate web React apps into native iOS and Android Expo apps with @expo/ui and Expo Router. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-web-to-native` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### book Academic Research & Papers (1)

_Academic paper lookup, arXiv/PDF/Markdown reading, citation metadata, and research literature workflows._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Hugging Face Papers](skills/huggingface-papers) | Look up and read Hugging Face Paper Pages and arXiv papers in Markdown, query structured paper metadata, and link models, datasets, and Spaces. | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-papers` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### acti Monitoring & Observability (1)

_Application performance monitoring, telemetry instrumentation, metrics querying, error tracking, and distributed tracing._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [EAS Observe](skills/eas-observe) | Instrument Expo apps with expo-observe and query startup, navigation, event, crash, and trace telemetry via EAS CLI. | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-observe` |

[↑ Back to Agent Skills Index](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### cred Payments & E-Commerce (16)

_Payment processing, billing, checkout, marketplace payouts, KYC onboarding, and e-commerce revenue workflows._

| Name | Summary | License | Stars | Audit | Directory |
| --- | --- | --- | ---: | --- | --- |
| [Stripe Connect Recommend](skills/connect-recommend) | Analyze business models and codebases to recommend Stripe Connect configurations, charge patterns, liability settings, and embedded components. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-recommend` |
| [Stripe Connect Verification Requirements](skills/connect-required-verification-information) | Query Stripe Connect onboarding and KYC verification requirements across platform countries, account countries, entity types, and capabilities. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-required-verification-information` |
| [Metronome Billing Integration](skills/metronome) | Guide Metronome usage-based billing integrations, covering event ingestion, billable metrics, contracts, rate cards, credits, and Stripe invoice sync. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/metronome` |
| [Stripe Apps Builder](skills/stripe-apps) | Build, modify, and review Stripe Apps, Dashboard UI extensions, script extensions, backends, webhooks, and Secret Store integrations. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-apps` |
| [Stripe Best Practices](skills/stripe-best-practices) | Official Stripe integration and security guide covering Checkout, PaymentIntents, Connect v2, Billing, Metronome, Stripe Tax, and Treasury. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-best-practices` |
| [Stripe Connect Recommend](skills/stripe-connect-recommend) | Recommends Stripe Connect v2 configurations, charge patterns, fee ownership, and embedded components from a business URL, description, or codebase. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-recommend` |
| [Stripe Connect Verification Requirements](skills/stripe-connect-required-verification-information) | Resolves country- and capability-specific KYC/KYB verification requirements for Stripe Connect accounts using Stripe's public documentation endpoints. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-required-verification-information` |
| [Stripe Docs Lookup](skills/stripe-docs) | Read and search Stripe documentation and API references directly from the terminal via the Stripe CLI, including gated docs. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-docs` |
| [Stripe Implementation Planner](skills/stripe-implementation-planner) | Plan Stripe product selection and integration architecture using `stripe tools plan` CLI or MCP based on business and payment models. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-implementation-planner` |
| [Stripe & Metronome Usage Billing](skills/stripe-metronome) | Guides Metronome usage-based billing integration, event ingestion, contracts, rate cards, commits/credits, and Stripe invoice synchronization. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-metronome` |
| [Stripe Pay](skills/stripe-pay) | Send business-to-business transfers or retrieve payment links via `stripe pay` and Stripe Directory with confirmation and dry-run safeguards. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-pay` |
| [Stripe Apps & Extensions](skills/stripe-stripe-apps) | Guides building, testing, and publishing Stripe Apps, Dashboard UI extensions, script extensions, custom workflow actions, and Secret Store auth. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-apps` |
| [Stripe Integration Best Practices](skills/stripe-stripe-best-practices) | Guides Stripe integration architecture across Checkout Sessions, PaymentIntents, Connect v2, Billing, Tax, Treasury, and API key/webhook security. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-best-practices` |
| [Stripe Docs](skills/stripe-stripe-docs) | Read and search Stripe documentation, API references, and gated docs directly from the terminal using the official Stripe CLI. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-docs` |
| [Stripe Implementation Planner](skills/stripe-stripe-implementation-planner) | Plan Stripe product selection and integration architecture from business requirements using the `stripe tools plan` CLI. | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-implementation-planner` |
| [Stripe Pay](skills/stripe-stripe-pay) | Look up Stripe business profiles and send transfers or share payment links via `stripe pay` with dry-run and confirmation safeguards. | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-pay` |

[↑ Back to Agent Skills Index](#catalog-skills)

<details>
<summary>More registered fine-grained sub-categories ready for curation (6) — click to view or recommend</summary>

New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml).

- 🌐 **Browser Automation** (`browser-automation`) — Headless or interactive browser control, DOM inspection, form flows, and E2E automation.
- 🔎 **Web Search & Scraping** (`web-search-scraping`) — Web search, Markdown extraction, site crawling/mapping, and structured web data collection.
- 🎙️ **Audio, Speech & Music** (`audio-speech-music`) — Speech-to-text transcription, TTS synthesis, podcast editing, and audio processing.
- 📚 **Knowledge Base & Collaboration** (`knowledge-base-notes`) — Wikis, note apps, calendars, mail, IM messaging, and team workspace integrations.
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
<summary>More registered fine-grained sub-categories ready for curation (26) — click to view or recommend</summary>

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
- work **Agent Workflow & Orchestration** (`agent-workflow-orchestration`) — Skill-routing protocols, multi-harness tool mappings, and agent execution orchestration.
- 🧩 **Agent Skill Authoring** (`agent-skill-authoring`) — Authoring, structuring, discovery optimization, and behavioral testing of AI agent skills.
- 🎓 **Education & Learning Guides** (`education-learning-guides`) — Product onboarding, interactive tutorials, course recommendations, and learning resource discovery.
- 🧐 **Critical Thinking & Verification** (`critical-thinking-verification`) — Fact-checking prompts, assumption probing, reasoning audits, and AI output discernment.
- plug **MCP Server Development** (`mcp-server-development`) — Design, SDK implementation, schema validation, and evaluation harnesses for Model Context Protocol (MCP) servers.
- spar **Prompt Engineering & Evals** (`prompt-engineering-evals`) — Authoring, benchmarking, evaluation harnesses, and trigger/prompt optimization for AI agents and skills.
- smar **Mobile App Development** (`mobile-app-development`) — iOS, Android, React Native, Expo, and cross-platform mobile application engineering and performance.
- book **Academic Research & Papers** (`academic-research-papers`) — Academic paper lookup, arXiv/PDF/Markdown reading, citation metadata, and research literature workflows.
- acti **Monitoring & Observability** (`monitoring-observability`) — Application performance monitoring, telemetry instrumentation, metrics querying, error tracking, and distributed tracing.
- cred **Payments & E-Commerce** (`payment-ecommerce`) — Payment processing, billing, checkout, marketplace payouts, KYC onboarding, and e-commerce revenue workflows.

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
