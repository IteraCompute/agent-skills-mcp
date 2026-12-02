# Google Scholar MCP Server Setup

Search Google Scholar articles by keyword or author/year filters and retrieve author citation profiles.

## Prerequisites
- Python >= 3.10 and [`uv`](https://docs.astral.sh/uv/) (or `pip`).

## Installation & Configuration
Clone the repository at the audited commit:

```bash
git clone https://github.com/JackKuo666/Google-Scholar-MCP-Server.git
cd Google-Scholar-MCP-Server
git checkout 738d60a4d69464731e7c5b3a61767c06ff2cec0d
uv venv
uv pip install -r requirements.txt
```

Add the server to your MCP client configuration (replace `/path/to/Google-Scholar-MCP-Server` with your local path):

```json
{
  "mcpServers": {
    "google-scholar": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/Google-Scholar-MCP-Server",
        "run",
        "python",
        "google_scholar_server.py"
      ]
    }
  }
}
```
