## Summary

<!-- Describe which Skill(s) or MCP server(s) this PR adds, updates, or removes. -->

- Entry type: `[ ] Skill` / `[ ] MCP Server` / `[ ] Repo Tooling or Docs`
- Sub-category (`catalog/categories.json`):
- New category added? `[ ] Yes` / `[ ] No`
- Upstream URL:
- Pinned Commit / Version:
- License (SPDX):

## Required Pre-Merge Checks

- [ ] `python -X utf8 scripts/validate_repo.py --sync-index` and `python -X utf8 scripts/validate_repo.py` pass with zero errors
- [ ] Every added/updated Skill or MCP includes `SOURCE.json` (with fine-grained `category`) and `AUDIT.md`
- [ ] If no existing sub-category fit cleanly, a new fine-grained category (with `en`, `zh-CN`, `ja`, `ko` names/descriptions) was added to `catalog/categories.json`
- [ ] All 4 multilingual READMEs (`README.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) and `catalog/index.json` are in sync
- [ ] Vendored Skills use a permissive OSI license (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `Unlicense`, `0BSD`, `MIT-0`) and include upstream `LICENSE`
- [ ] MCP entries include vetted `mcp.json`, `README.md`, pinned version/commit, and complete source audit report (no unvetted bundled binaries or full third-party repos)

## Security Audit Summary

<!-- Paste key findings, required permissions/env vars, and confirmation that every file was inspected. -->
