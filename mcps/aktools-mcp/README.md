# AKTools MCP Server (`aktools==0.1.13`)

## Prerequisites
- Python >= 3.11.5 and `uv` (`uvx`) installed.

## Setup
1. Add the JSON block above to your MCP client configuration. Remove the `env` block if you want `save_data` to default to `~/.aktools/data`.
2. On first run, `uvx` installs `aktools` and `akshare` (~150 MB).
3. Use `search_interfaces`, `describe_interface`, `get_data`, and `save_data` to discover and fetch stock, fund, futures, bond, and macro datasets.
