# Semble MCP Server (`semble[mcp]==0.9.0`)

Local-first hybrid semantic + lexical code search MCP server for AI coding agents, built on `tree-sitter`, `model2vec` (`blink-code-16M-int8`), and `shimmer` sparse embeddings.

## Prerequisites
- Python >= 3.10 and `uv` (`uvx`)
- `git` (only needed when indexing remote `https://` repository URLs)

## Setup
1. Add the configuration in `mcp.json` to your MCP client (`uvx --from "semble[mcp]==0.9.0" semble`).
2. On first run, Semble downloads the CPU embedding models (`minishlab/blink-code-16M-int8` and `minishlab/shimmer`) into your local Hugging Face cache (`~/.cache/huggingface/` or `$HF_HOME`).
3. Optional environment variables:
   - `SEMBLE_CACHE_LOCATION`: Override the default OS cache directory for saved repo indexes and token-savings stats.
   - `SEMBLE_MODEL_NAME` / `SEMBLE_SPARSE_MODEL_NAME`: Point to local Model2Vec/Shimmer model directories for fully offline environments.
   - `SEMBLE_INDEX_WORKERS`: Worker process count during indexing (default `4`; set `0` to disable multiprocessing).
