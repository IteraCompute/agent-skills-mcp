# MCP Kali Server Setup

**MCP Kali Server** connects MCP clients (`client.py`) to a local or SSH-tunneled Kali Linux Flask API (`server.py`) for authorized penetration testing and CTF workflows.

## 1. Start the Kali API Server (Localhost Only)

On your Kali Linux environment (checkout commit `00154c053845b2ec4c3eef49ad09dd9bb2d3b7aa`):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 server.py --ip 127.0.0.1 --port 5000
```

> **Security Note**: `server.py` is unauthenticated. Always bind to `127.0.0.1` and use an SSH tunnel (`ssh -L 5000:localhost:5000 user@kali-host`) for remote access.

## 2. Configure Your MCP Client

```json
{
  "mcpServers": {
    "mcp-kali-server": {
      "command": "python3",
      "args": [
        "/path/to/MCP-Kali-Server/client.py",
        "--server",
        "http://127.0.0.1:5000"
      ]
    }
  }
}
```
