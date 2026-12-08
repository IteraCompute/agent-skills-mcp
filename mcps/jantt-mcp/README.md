# Jantt MCP Setup

`@jantt/mcp` (`1.1.0`) is the official Model Context Protocol (MCP) stdio server for the Jantt project scheduling and Gantt chart engine. It operates deterministically on Jantt JSON plans without modifying local files or making network calls.

## Prerequisites

- **Node.js** `^20.19.0 || >=22.12.0`

## Configuration

```json
{
  "mcpServers": {
    "jantt": {
      "command": "npx",
      "args": ["-y", "@jantt/mcp@1.1.0"]
    }
  }
}
```

## Available Tools

- `jantt_inspect_plan` — Validate plan JSON, compute critical path, date span, and per-assignee workload
- `jantt_add_task` — Insert a task, enforce cycle/validation checks, and resolve dependency cascades
- `jantt_reschedule_task` — Move an existing task and cascade successor dates deterministically
- `jantt_audit_schedule` — Run DCMA-14 schedule health checks (leads, lags, float, open ends, constraints) with integrity score
- `jantt_diff_plans` — Compare baseline vs. updated plans, reporting field changes and slip days
- `jantt_export_csv` — Export a schedule to RFC-4180 CSV
