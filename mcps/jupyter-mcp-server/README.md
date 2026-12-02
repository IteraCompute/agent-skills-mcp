# Jupyter MCP Server (v2.2.6)

Connect your MCP client to a running JupyterLab or Jupyter Server instance for real-time notebook editing and cell execution.

## Prerequisites
Install JupyterLab with real-time collaboration and start it with a token:
```bash
pip install jupyterlab jupyter-collaboration jupyter-mcp-tools ipykernel
jupyter lab --port 8888 --IdentityProvider.token YOUR_JUPYTER_TOKEN --ip 0.0.0.0
```

## Run with uvx (Recommended)
```bash
uvx jupyter-mcp-server==2.2.6
```

## Client Configuration
Add the server to your MCP client using `uvx jupyter-mcp-server==2.2.6` and set `JUPYTER_URL`, `JUPYTER_TOKEN`, and `ALLOW_IMG_OUTPUT` (`true` or `false`). You can also run via Docker (`datalayer/jupyter-mcp-server`).
