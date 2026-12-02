# IteraCompute Agent Skills & MCP Governance (`AGENTS.md`)

This repository (`IteraCompute/agent-skills-mcp`) is a public, security-audited, multilingual catalog of high-rated AI Agent Skills and Model Context Protocol (MCP) servers maintained by IteraCompute.

## Hard Rules (Non-Negotiable)

1. **No GitHub Actions**: Per IteraCompute organization policy, GitHub Actions is disabled for this repository. Do NOT add `.github/workflows/` or enable Actions. All validation, discovery, security auditing, and PR pre-review run locally via Antigravity Scheduled Automation or maintainer CLI.
2. **Mandatory Security & Code Scan Before Entry**:
   - NO Skill or MCP may enter `skills/` or `mcps/` without BOTH:
     1. Running deterministic static preflight (`python -X utf8 scripts/security_preflight.py <staged_dir>`), AND
     2. Direct line-by-line AI inspection of the actual source files (`SKILL.md`, bundled scripts/templates for Skills; `package.json`/`pyproject.toml`, entrypoints, tool definitions, network/filesystem calls, and README maintenance notices for MCP servers).
   - Static preflight is a **minimum floor**, never a substitute for reading the code and prompts yourself.
   - Any unmitigated **Critical** finding (prompt injection / hidden instructions, credential or `.env`/`~/.ssh`/`~/.aws`/token exfiltration, `curl|sh` or obfuscated RCE, malicious install hooks, typosquatted packages, undisclosed remote telemetry) or upstream deprecation MUST be **BLOCKED** and logged in `catalog/rejected.json`.
3. **Hybrid Distribution & Open-Source License Compliance**:
   - **Skills (`skills/<slug>/`)**:
     - Permissive OSI licenses (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `Unlicense`, `0BSD`, `MIT-0`): Vendor the vetted skill directory cleanly (`SKILL.md` + resources + upstream `LICENSE` + `SOURCE.json` + `AUDIT.md` + SHA-256 checksums for every vendored file).
     - Non-permissive / unclear licenses: Do NOT vendor upstream files.
   - **MCP Servers (`mcps/<slug>/`)**:
     - Shallow-clone via `python -X utf8 scripts/staging_helper.py clone <slug> <https_url>` into gitignored `.staging/<slug>`, run `security_preflight.py`, inspect source code and dependencies, then commit ONLY the audited package files (`mcp.json`, `README.md`, `SOURCE.json`, `AUDIT.md`).
     - Clean `.staging/` immediately via `python -X utf8 scripts/staging_helper.py clean`.
4. **Two-Level Fine-Grained Categorization & Multilingual README Sync (Mandatory)**:
   - Every entry MUST first belong to its top-level type (`skills/` vs. `mcps/`), and MUST set a fine-grained `"category"` slug in `SOURCE.json` registered in `catalog/categories.json`.
   - Generic catch-all buckets (`other`, `misc`, `general`, `uncategorized`) are **forbidden**.
   - **Create New Fine-Grained Categories Proactively**: If a newly audited Skill or MCP does not fit an existing sub-category cleanly (e.g., 3D modeling, legal/contract review, mobile app build, e-commerce ops), add a new specific category entry to `catalog/categories.json` with concise, accurate `names` and `descriptions` in all 4 supported locales (`en`, `zh-CN`, `ja`, `ko`). Keep categories fine-grained rather than lumping unrelated tools together.
   - **Multilingual Metadata**: Every curated entry's `SOURCE.json` MUST populate `i18n` (`zh-CN`, `ja`, `ko`) with localized `name` and `summary` so all four READMEs (`README.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) render natively when synced via `python -X utf8 scripts/validate_repo.py --sync-index`.
5. **PR-Only Workflow (`main` Protected)**:
   - Never push daily curation directly to `main`. Always branch from latest `origin/main` (`curation/YYYY-MM-DD`), commit validated changes, push the branch, and open a Pull Request labeled `daily-curation` for maintainer (`@K-3-LT` / `@aikevan`) review and merge.
   - Do NOT self-merge PRs during automated runs unless explicitly instructed in an interactive session by a maintainer.
6. **External Community PR Pre-Review**:
   - On every daily run, inspect all open PRs (`gh pr list --state open`) not yet audited at their latest head SHA.
   - Inspect diff and files safely (never execute untrusted PR scripts!), run `scripts/security_preflight.py` and `scripts/validate_repo.py`, verify fine-grained category placement and multilingual README sync, post a structured GitHub PR review comment with findings + risk verdict, and apply the appropriate label (`audit:pass`, `audit:warn`, or `audit:block`).

## Daily Curation Procedure

1. Sync local clone with `origin/main` cleanly (`git fetch origin`, `git checkout main`, `git pull --ff-only origin main`).
2. **Phase A — Audit Open Community PRs & Issues**:
   - Review any open unreviewed PRs (or PRs with new commits since the last audit comment), checking security, license, fine-grained categorization, and README sync; post a structured review comment + label (`audit:pass` / `audit:warn` / `audit:block`).
   - Review open `[Recommend]` Issues and include eligible nominations in today's candidate pool.
3. **Phase B — Discover Diverse High-Rated Candidates**:
   - Run `python -X utf8 scripts/discover_candidates.py --limit 12` to gather top-rated Skills, MCP servers, repo sizes (`size_kb`), and empty sub-categories from `catalog/categories.json`.
   - Select **2–4** highest-value candidates per day, prioritizing **domain diversity** (gradually filling underrepresented categories such as video creation, image/design, docs, databases, devops, data analysis, etc. alongside engineering tools) and skipping oversized media monorepos or deprecated repos.
4. **Phase C — Stage, Scan, Audit & Categorize Every Candidate**:
   - Stage each candidate via `python -X utf8 scripts/staging_helper.py clone <slug> <https_repo_url>` (timeout-protected shallow clone inside `.staging/`).
   - Run `python -X utf8 scripts/security_preflight.py .staging/<slug> --max-findings 40` and read the full report + actual source/prompt files.
   - Reject anything failing security, license, maintenance, or practical usefulness checks (log in `catalog/rejected.json`).
   - Assign the most accurate fine-grained `"category"` from `catalog/categories.json` — or create a **new fine-grained category** (with `en`, `zh-CN`, `ja`, `ko` names/descriptions) when no existing category is specific enough.
   - For passing Skills, run `python -X utf8 scripts/staging_helper.py copy-skill <slug> <upstream_path> <dest_slug>`, then write `SOURCE.json` (with `category` + 4-language `i18n` + `file_sha256`) and `AUDIT.md`. For passing MCPs, write `mcps/<slug>/{mcp.json,README.md,SOURCE.json,AUDIT.md}`.
   - Clean up `.staging/` immediately via `python -X utf8 scripts/staging_helper.py clean`.
5. **Phase D — Sync All 4 Multilingual READMEs, Validate & Open PR**:
   - Run `python -X utf8 scripts/validate_repo.py --sync-index`, `python -X utf8 scripts/validate_repo.py`, and `python -X utf8 -m unittest discover -s scripts/tests -v` (all must exit 0).
   - If there are vetted additions/updates, push branch `curation/YYYY-MM-DD` and open (or update) today's PR with a clear table summarizing each candidate, category (highlighting any newly created categories), upstream stars, pinned commit/version, license, scan summary, and rejected items; then switch local working copy back to `main`.
   - If nothing new qualified today, do NOT create an empty PR; simply summarize the run status and any reviewed PRs/Issues.
