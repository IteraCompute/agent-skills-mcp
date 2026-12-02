# EMCP Tools (Elementor & WordPress MCP) Setup

## Prerequisites
- WordPress 6.9+ and PHP 8.1+ with the **EMCP Tools** plugin (`3.22.2`) installed and activated.
- A WordPress Application Password created under **Users → Profile → Application Passwords**.
- Node.js 18+ on the client machine running the stdio proxy.

## Configuration (Remote via npx proxy)
```json
{
  "mcpServers": {
    "emcp-tools": {
      "command": "npx",
      "args": ["-y", "@msrbuilds/emcp-proxy@1.11.0"],
      "env": {
        "WP_URL": "https://your-wordpress-site.example.com",
        "WP_USERNAME": "YOUR_WP_USERNAME",
        "WP_APP_PASSWORD": "YOUR_WP_APPLICATION_PASSWORD",
        "MCP_PROTOCOL_VERSION": "2024-11-05"
      }
    }
  }
}
```

## Security Notes
- Write and destructive tools are disabled by default; enable only needed capabilities in **EMCP Tools → Tools**.
