# Security & Quality Audit — Semble MCP Server

- **Upstream**: `MinishLab/semble` (`.`)
- **Pinned Commit**: `22a6c4c6ec1a35ada3ac9dac7682df26f302576c`
- **License**: `MIT`
- **Category**: `code-search-intelligence`
- **Audit Date**: `2026-12-07`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `219` (`7,657,505` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `22a6c4c6ec1a35ada3ac9dac7682df26f302576c`
- **Package / Version**: `semble[mcp]==0.9.0` (`pyproject.toml`, `src/semble/version.py`)

### Inspected Files
- `pyproject.toml`, `LICENSE` (MIT), `README.md`, `docs/installation.md`
- `src/semble/mcp.py` (337 lines), `src/semble/cli.py` (393 lines), `src/semble/version.py`
- `src/semble/index/index.py`, `src/semble/index/dense.py`, `src/semble/index/files.py`, `src/semble/cache.py`, `src/semble/utils.py`, `src/semble/installer/agents.py`

### Preflight Findings Disposition
- `0` critical findings.
- All `7` high findings are benign:
  1. `.gitignore:195` lists `.pypirc` in ignore rules (`sensitive-credential-path`).
  2. `docs/installation.md:448,452,458,462,466,468` contain U+200B zero-width space characters immediately before nested markdown code fences (`\u200b```bash`) used to escape nested code blocks inside a markdown snippet (`unicode-zero-width`).
- None of the Python runtime modules (`src/semble/**`) contain hidden instructions, credential access, or telemetry.

### Permissions, Network & Caveats
- **Zero Telemetry**: Token-savings stats (`semble savings`) and indexes are stored strictly locally under the OS cache directory (`SEMBLE_CACHE_LOCATION`).
- **Git URL & Subprocess Safety**: In `src/semble/mcp.py:42-43` and `src/semble/index/index.py:248-252`, MCP `repo` inputs only allow local paths or `https://`/`http://` git URLs, and `subprocess.run(["git", "clone", "--depth", "1", "--", url, tmp_dir])` uses `--` to prevent git option injection with `stdin=subprocess.DEVNULL` and explicit timeout (`SEMBLE_CLONE_TIMEOUT`).
- **First-Run Model Download**: On first run, `model2vec` / `huggingface_hub` downloads `minishlab/blink-code-16M-int8` and `minishlab/shimmer` into the local Hugging Face cache (`~/.cache/huggingface/`); offline environments can override via `SEMBLE_MODEL_NAME` and `SEMBLE_SPARSE_MODEL_NAME`.
