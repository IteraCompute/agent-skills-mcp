# Webclaw MCP Setup

Run the pinned `@webclaw/mcp@0.7.5` zero-install stdio launcher via `npx`:

```json
{
  "mcpServers": {
    "webclaw": {
      "command": "npx",
      "args": ["-y", "@webclaw/mcp@0.7.5"],
      "env": {
        "WEBCLAW_API_KEY": "your-webclaw-api-key-optional"
      }
    }
  }
}
```

## Notes
- Core tools (`scrape`, `select`, `crawl`, `map`, `batch`, `diff`, `brand`) run locally without an API key.
- `WEBCLAW_API_KEY` is optional and enables hosted fallback (`api.webclaw.io`) for bot-protected sites, JS rendering, `search`, and `research`.
- `extract` and `summarize` require either local Ollama (`OLLAMA_HOST`) or an LLM provider key (`OPENAI_API_KEY` / `ANTHROPIC_API_KEY`).
- Alternatively, pass `WEBCLAW_MCP_BIN` pointing to a locally built `webclaw-mcp` binary to skip downloading the prebuilt release binary.
