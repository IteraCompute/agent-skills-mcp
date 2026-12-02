# Qanat MCP Setup

Qanat (`qanat-fdtl==0.12.3`) serves point-in-time SEC EDGAR filing data and user-defined financial metrics over MCP stdio.

## Prerequisites
- Python 3.10+ and `uv` / `uvx`
- Initialize a workspace first using `uvx --from qanat-fdtl==0.12.3 qanat init my-research --demo` and run the MCP server from that project directory.

## Configuration
Set `SEC_USER_AGENT` to your name and contact email as required by SEC EDGAR. Use `--scope research` (or `--scope data`) to limit agent write capabilities.
