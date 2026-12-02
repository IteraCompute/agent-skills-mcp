# Contributing to IteraCompute/agent-skills-mcp

Welcome! Everyone is free to clone, download, recommend entries via Issues, or submit Pull Requests.

## 1. Recommend a Skill or MCP (Easiest)

Open an Issue using **[Recommend a Skill or MCP Server](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)** with the upstream URL, license, and why it is valuable. Our daily curation pipeline reviews community recommendations automatically.

## 2. Submit a Pull Request

All PRs targeting `main` require:
1. **Automated + AI Security Audit**: Our daily review job (and/or maintainer audit) scans every added or modified entry and posts an audit verdict (`audit:pass`, `audit:warn`, or `audit:block`).
2. **Maintainer Approval**: Final merge is performed by `@K-3-LT` or `@aikevan`.

### Two-Level Fine-Grained Categorization

1. Place **Agent Skills** under `skills/<slug>/` and **MCP Servers** under `mcps/<slug>/`.
2. Set `"category"` in `SOURCE.json` to an accurate fine-grained slug from [`catalog/categories.json`](catalog/categories.json) (e.g., `video-creation`, `browser-automation`, `architecture-planning`). Generic catch-all buckets (`other`, `misc`, `general`) are rejected by the validator.
3. **Need a more specific category?** Add a brand-new fine-grained category to `catalog/categories.json` with `names` and `descriptions` for all 4 locales (`en`, `zh-CN`, `ja`, `ko`).
4. Optionally add localized `i18n` (`zh-CN`, `ja`, `ko`) `name` and `summary` in `SOURCE.json` (if omitted, localized READMEs fall back cleanly to English).

### Directory Conventions

- **Agent Skills (`skills/<slug>/`)** — *Hybrid vendored mode (permissive OSI licenses only)*:
  - `SKILL.md` (and any vetted supporting scripts/references from upstream)
  - `LICENSE` (exact upstream permissive license: `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `Unlicense`, `0BSD`, `MIT-0`)
  - `SOURCE.json` (metadata, `"category"`, optional `"i18n"`, upstream URL, pinned commit SHA, license, popularity snapshot, SHA-256 map of all vendored files)
  - `AUDIT.md` (security & quality audit summary referencing the pinned commit)

- **MCP Servers (`mcps/<slug>/`)** — *Vetted config package mode*:
  - `mcp.json` (ready-to-use MCP client config with pinned package version/command and explicit placeholder env vars)
  - `README.md` (overview, capabilities, installation & required permissions)
  - `SOURCE.json` (metadata, `"category"`, optional `"i18n"`, upstream URL, pinned commit SHA / package version, license, popularity snapshot)
  - `AUDIT.md` (security audit report of the pinned upstream source code)

### Local Validation & Multilingual README Sync Before Opening a PR

```bash
python -X utf8 scripts/validate_repo.py --sync-index
python -X utf8 scripts/validate_repo.py
python -X utf8 -m unittest discover -s scripts/tests -v
```

`--sync-index` automatically updates `catalog/index.json` and all four localized READMEs (`README.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`). Make sure `validate_repo.py` exits with code `0`.
