# Hass-MCP Setup

`hass-mcp` (`0.6.2`) connects MCP clients to your Home Assistant instance for entity control, domain summaries, automation troubleshooting, recorder statistics, and Lovelace dashboard editing.

## Prerequisites

- A running Home Assistant instance and a Long-Lived Access Token
- `uv` (with Python >= 3.13) or Docker

## Configuration (`uvx`)

```json
{
  "mcpServers": {
    "hass-mcp": {
      "command": "uvx",
      "args": ["hass-mcp==0.6.2"],
      "env": {
        "HA_URL": "http://homeassistant.local:8123",
        "HA_TOKEN": "your-home-assistant-long-lived-token"
      }
    }
  }
}
```

Alternatively, run via Docker with `docker run -i --rm -e HA_URL -e HA_TOKEN voska/hass-mcp:0.6.2`. For local Docker setups, use `http://host.docker.internal:8123` as `HA_URL`.
