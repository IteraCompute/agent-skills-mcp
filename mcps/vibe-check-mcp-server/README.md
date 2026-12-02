# Vibe Check MCP Server (v2.9.0)

Metacognitive agent oversight server providing `vibe_check`, `vibe_learn`, and session constitution tools to prevent reasoning lock-in and over-engineering.

## Prerequisites

- Node.js `>=20.0.0`
- An API key for Gemini (`GEMINI_API_KEY`), OpenAI (`OPENAI_API_KEY`), OpenRouter (`OPENROUTER_API_KEY`), or Anthropic (`ANTHROPIC_API_KEY`)

## Run via npx (stdio)

```bash
npx -y @pv-bhat/vibe-check-mcp@2.9.0 start --stdio
```

For HTTP transport:

```bash
npx -y @pv-bhat/vibe-check-mcp@2.9.0 start --http --port 2091
```
