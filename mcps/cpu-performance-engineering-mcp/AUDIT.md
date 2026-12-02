# Security & Quality Audit — CPU Performance Engineering MCP

- **Upstream**: `usamahz/cpu-performance-engineering` (`.`)
- **Pinned Commit**: `3f2337bf7cb1851bec66797391ace7d88c60546f`
- **License**: `MIT`
- **Category**: `systems-programming`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `258` (`3,763,261` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `cpu-performance-engineering-mcp` (`usamahz/cpu-performance-engineering`)
- **Pinned Commit**: `3f2337bf7cb1851bec66797391ace7d88c60546f`
- **Verdict**: `PASS`

### Inspected Files
- `README.md`, `misc/mcp/README.md`, `misc/mcp/pyproject.toml`, `misc/mcp/server.json`
- `misc/mcp/src/cpu_perf/__main__.py`
- `misc/mcp/tests/test_library.py`

### Preflight Findings Disposition
- **High (`raw-public-ip-url`)** in `misc/mcp/tests/test_library.py` (line 81): Benign unit test (`test_address_checks`, `test_refusals`) verifying that `Fetcher` refuses `file://`, `ftp://`, `localhost`, link-local metadata (`169.254.169.254`), and private/loopback IP ranges to prevent SSRF.

### Permissions, Env Vars & Caveats
- Genuine read-only MCP server (`cpu-perf==0.1.1` on PyPI) serving the curated CPU performance reading list, benchmarks, and a locally built SQLite FTS5 + embedding index (`model2vec` / `potion-base-8M`).
- No credentials or API keys required; optional env vars include `CPU_PERF_DATA_DIR`, `CPU_PERF_EMBED_MODEL=none`, `CPU_PERF_AUTO_UPDATE=0`, `CPU_PERF_AUTO_INDEX=0`, and `CPU_PERF_RESPECT_ROBOTS=1`.
- First run downloads `potion-base-8M` from Hugging Face and indexes public URLs listed in the repository (disable via `--no-auto-index` or `--embed-model none` for offline use).
