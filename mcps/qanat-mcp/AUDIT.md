# Security & Quality Audit — Qanat MCP

- **Upstream**: `fidetolabs/qanat` (`.`)
- **Pinned Commit**: `1fbe05222318359467fb105ead1f6393dc358b6a`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `149` (`2,693,213` bytes)
- Findings: `critical: 2`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict: `PASS_WITH_NOTES`** | **Pinned Commit:** `1fbe05222318359467fb105ead1f6393dc358b6a`

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `README.md`, `CHANGELOG.md`, `src/qanat/__init__.py`, `src/qanat/__main__.py`, `src/qanat/cli.py`, `src/qanat/mcp.py`, `src/qanat/store.py`

### Security & Preflight Disposition
- **Preflight findings (`2 critical`):** Both `prompt-injection-silent-exfil` hits (`CHANGELOG.md:841` *"the dependent silently read nothing."* and `src/qanat/store.py:267` *"silently read as a few minutes after 1970."*) were inspected and confirmed as **false positives**—benign technical documentation/comments explaining SQL dependency sequencing and Unix epoch magnitude parsing.
- No credential exfiltration, hidden instructions, or order-execution capabilities exist (explicitly read-only/research-only).

### Permissions, Env Vars & Caveats
- **Env vars:** `SEC_USER_AGENT` (required by SEC EDGAR fair-access policy, e.g. `"Your Name you@example.com"`); optional `QANAT_HOME`, `QANAT_MCP_TOKEN` (HTTP mode).
- **Caveats:** Requires an initialized Qanat project (`qanat init my-research --demo`) in the working directory or via `-p`. Recommended `--scope research` (or `data`) to prevent agents from modifying pipeline/metric definitions.
