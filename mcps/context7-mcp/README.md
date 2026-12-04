# Context7 MCP Setup

Requires Node.js `>= 20.18.1` and outbound HTTPS access to `https://context7.com/api`. Works out of the box without credentials for public documentation queries.

- **stdio (default):** Run `npx -y @upstash/context7-mcp@4.9.3`.
- **Optional API key (higher rate limits & private repos):** Set `CONTEXT7_API_KEY` in your MCP client `env` block or pass `--api-key <YOUR_CONTEXT7_API_KEY>`.
- **Optional experimental code-search tools:** Set `CONTEXT7_EXPERIMENTAL=1` or pass `--experimental` to enable `grep-code`, `glob-code`, `read-code`, `find-symbol`, `get-upgrade-guide`, and `submit-docs-feedback`.
- **Optional HTTP transport:** Run `npx -y @upstash/context7-mcp@4.9.3 --transport http --port 3000`. Note that HTTP mode starts an embedded local Prometheus `/metrics` endpoint on `127.0.0.1:9464` unless `OTEL_SDK_DISABLED=true` or `OTEL_METRICS_EXPORTER` excludes `prometheus` (stdio mode does not start Prometheus).
