# Apple Docs MCP Setup

Search Apple Developer Documentation (SwiftUI, UIKit, Foundation, macOS, visionOS) and bundled WWDC 2014–2025 sessions directly from any MCP client.

## Configuration (Pinned `1.0.26`)

Add to your MCP client configuration (requires Node.js):

```json
{
  "mcpServers": {
    "apple-docs": {
      "command": "npx",
      "args": ["-y", "@kimsungwhee/apple-docs-mcp@1.0.26"]
    }
  }
}
```

## Optional Environment Variables

No API keys are required. Optional HTTP client tuning variables:

- `DEFAULT_ACCEPT_LANGUAGE`: Override `Accept-Language` header (default `en-US,en;q=0.9`).
- `SIMPLE_HEADERS_MODE`: Set `"true"` to send minimal HTTP headers.
- `DISABLE_SEC_FETCH`: Set `"true"` to omit `Sec-Fetch-*` headers.
