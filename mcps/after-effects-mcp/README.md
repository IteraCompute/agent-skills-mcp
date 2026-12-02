# After Effects MCP Server Setup

`after-effects-mcp` (`v1.0.0`) enables AI clients to control Adobe After Effects via an ExtendScript ScriptUI bridge panel (`mcp-bridge-auto.jsx`). Because this package is not published on npm, build it from a local checkout.

## Prerequisites
- Adobe After Effects (2022 or later)
- Node.js `>=14` and `npm`

## 1. Clone and Build

```bash
git clone https://github.com/Dakkshin/after-effects-mcp.git
cd after-effects-mcp
npm install
npm run build
```

## 2. Install the After Effects Bridge Panel

Run the helper script (may prompt for admin/sudo permissions to write to After Effects' `ScriptUI Panels` folder), or manually copy `build/scripts/mcp-bridge-auto.jsx` into your After Effects `ScriptUI Panels` directory:

```bash
npm run install-bridge
```

In After Effects:
1. Enable **Allow Scripts to Write Files and Access Network** under **Scripting & Expressions** preferences.
2. Restart After Effects and open **Window > mcp-bridge-auto.jsx** with **Auto-run commands** enabled.

## 3. Configure Your MCP Client

Update `/path/to/after-effects-mcp/build/index.js` to your local clone path:

```json
{
  "mcpServers": {
    "AfterEffectsMCP": {
      "command": "node",
      "args": ["/path/to/after-effects-mcp/build/index.js"]
    }
  }
}
```
