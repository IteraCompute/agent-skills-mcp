# Nano Banana MCP Server Setup

Run the Gemini image generation MCP server with `uvx` pinned to `0.4.7` (or `pip install nanobanana-mcp-server==0.4.7`).

## Configuration (API Key)

```json
{
  "mcpServers": {
    "nanobanana": {
      "command": "uvx",
      "args": ["nanobanana-mcp-server==0.4.7"],
      "env": {
        "GEMINI_API_KEY": "your-gemini-api-key"
      }
    }
  }
}
```

## Vertex AI ADC Configuration

Set `"NANOBANANA_AUTH_METHOD": "vertex_ai"`, `"GCP_PROJECT_ID": "your-gcp-project-id"`, and `"GCP_REGION": "global"` in `env`. Generated images are stored in `IMAGE_OUTPUT_DIR` (default `~/nanobanana-images`).
