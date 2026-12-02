# JS Reverse MCP (js-reverse-mcp v4.0.5)

An AI-first JavaScript reverse-engineering MCP server built on Chrome DevTools Protocol and a dedicated `@zhizhuodemao/patchright` build (with optional `--cloak` CloakBrowser support).

## Prerequisites
- Node.js `>=20.19.0` (or `>=22.12.0`)
- Google Chrome installed locally

## Setup

Add the server to your MCP client using `npx`. Pass `--allowedRoots` to restrict local file read/write tools to a specific directory, or `--isolated` to avoid persisting browser cookies/storage across sessions:

```bash
npx -y js-reverse-mcp@4.0.5 --allowedRoots /path/to/workspace
```

### Useful Flags
- `--allowedRoots <dir>`: Restricts local file I/O (`save_script_source`, `evaluate_script` local input, network exports).
- `--isolated`: Uses a temporary browser profile cleared on exit.
- `--browserUrl <http://127.0.0.1:9222>`: Attach to an existing Chrome CDP endpoint.
- `--cloak`: Use CloakBrowser (run `npx cloakbrowser install` first to pre-download the binary).
