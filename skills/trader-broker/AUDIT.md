# Security & Quality Audit — Trader Broker

- **Upstream**: `Jakeschincariol/day-trader-skill` (`trader-broker`)
- **Pinned Commit**: `3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `3` (`45,165` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd` (`Jakeschincariol/day-trader-skill`, MIT)

### Inspected Files
- `SKILL.md` (212 lines) — 3-gate approval protocol, Alpaca MCP & Interactive Brokers connector setup, and safety constraints.
- `ticket.py` (720 lines) — Python standard library only (`argparse`, `datetime`, `hashlib`, `json`, `os`, `re`, `sys`).
- `claude_desktop_config.example.json` (14 lines) — sample Claude Desktop MCP config with placeholder credentials and `ALPACA_PAPER_TRADE="true"`.

### Preflight Findings Disposition
- `0 critical, 0 high, 0 medium, 0 info` — full source audit verified `ticket.py` makes zero network calls and contains no embedded secrets, obfuscation, or shell execution.

### Security & Quality Assessment
- Strong human-in-the-loop architecture: orders require (1) same-day SHA-256 fingerprint `PASS` in `trader/state/risk.json`, (2) strict single-order explicit `"yes"` parsed by `ticket.py approve` (rejecting `"ok"`, `"sure"`, batch words, doubt words, or mismatched tickers/amounts), and (3) host MCP `"Needs approval"` / Allow-once permission card.
- Explicitly prohibits pasting API keys into chat, defaults to paper trading, and recommends blocking destructive/high-risk broker tools (`close_all_positions`, `cancel_all_orders`, options/crypto orders).

### Required Permissions / Env Vars & Caveats
- **Local State**: Reads/writes `trader/orders.json`, `trader/portfolio.json`, `trader/plan.json`, `trader/config.json`, `trader/state/risk.json`, and `trader/state/broker.json`.
- **Caveats**: Setup Guide A configures `uvx alpaca-mcp-server` without a pinned version specifier in `claude_desktop_config.example.json` (though `SKILL.md` notes v2.4.0); users should pin the package version, keep `ALPACA_PAPER_TRADE="true"`, and enforce `"Needs approval"` on order-mutating MCP tools. Setup Guide B uses Interactive Brokers' connector (`https://api.ibkr.com/v1/api/mcp`).
