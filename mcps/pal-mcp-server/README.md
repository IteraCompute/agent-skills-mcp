# PAL MCP Server (`pal-mcp-server` v9.8.2)

## Prerequisites
- Python `>= 3.10` (`3.12` recommended), `git`, and [`uv`](https://docs.astral.sh/uv/)
- At least one AI provider API key (e.g., `GEMINI_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, `XAI_API_KEY`, or local `CUSTOM_API_URL` for Ollama).

## Stdio Configuration (Pinned)
```json
{
  "mcpServers": {
    "pal": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/BeehiveInnovations/pal-mcp-server.git@7afc7c1cc96e23992c8f105f960132c657883bb1",
        "pal-mcp-server"
      ],
      "env": {
        "GEMINI_API_KEY": "<YOUR_GEMINI_API_KEY>",
        "DEFAULT_MODEL": "auto"
      }
    }
  }
}
```

## Notes
- Remove unused provider keys from `env` and increase client tool timeouts (>= 300s) for deep-reasoning or multi-model `consensus` / `clink` workflows.
