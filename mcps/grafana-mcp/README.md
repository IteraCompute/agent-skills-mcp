# Grafana MCP Server (`grafana/mcp-grafana` `v2.5.0`)

Official Model Context Protocol (MCP) server for Grafana, enabling AI agents to search and inspect dashboards, query Prometheus/Loki/Tempo/Pyroscope datasources, manage alerting rules, and triage Grafana Incident & OnCall workflows.

## Prerequisites
- Docker (for pinned `grafana/mcp-grafana:v2.5.0` image), or `uv` (`uvx mcp-grafana==2.2.0` if using the PyPI wheel), or a verified binary from [GitHub Releases](https://github.com/grafana/mcp-grafana/releases/tag/v2.5.0).
- A Grafana 9.0+ instance and a Grafana Service Account Token (`GRAFANA_SERVICE_ACCOUNT_TOKEN`) with least-privilege scopes.

## Setup
1. Create a Grafana Service Account and token with only the scopes needed (read-only recommended for initial evaluation).
2. Add the configuration in `mcp.json` to your MCP client and set `GRAFANA_URL` and `GRAFANA_SERVICE_ACCOUNT_TOKEN`.
3. `GRAFANA_USAGE_STATS=disabled` and `DO_NOT_TRACK=1` are set by default in `mcp.json` to opt out of anonymous session telemetry to `stats.grafana.org`.
4. Pass `--disable-write` or `--disable-query` if you want to restrict mutation or raw datasource query tools.
