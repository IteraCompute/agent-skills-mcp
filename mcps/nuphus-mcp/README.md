# Nuphus MCP Setup

1. Install and run via npm with pinned version `@nuphus/nuphus-mcp@0.3.4` (`npm install -g @nuphus/nuphus-mcp@0.3.4` or `npx -y @nuphus/nuphus-mcp@0.3.4`), which selects the prebuilt native binary for Windows, macOS, or Linux.
2. Enable strict write confirmation (`--confirm-write` or `NUPHUS_MCP_CONFIRM_WRITE=1`) so destructive desktop and browser actions require explicit `"confirm": true`.
3. Optional BYOK vision configuration: set `NUPHUS_MCP_VISION_API_KEY`, `NUPHUS_MCP_VISION_MODEL`, and optionally `NUPHUS_MCP_VISION_BASE_URL` for `desktop_vision`. Local `desktop_perceive` OCR and all browser tools work without an API key (Chrome or Edge required for `browser_*` tools).
