# Security & Quality Audit — Darknet Threat Intelligence MCP Server

- **Upstream**: `badchars/darknet-mcp-server` (`.`)
- **Pinned Commit**: `8a19a37a03b302452bfabb30599d64669c374bfd`
- **License**: `MIT`
- **Category**: `osint-global-intelligence`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `72` (`1,376,387` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security Audit: `darknet-mcp-server`

- **Pinned Commit:** `8a19a37a03b302452bfabb30599d64669c374bfd`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `CLAUDE.md`, `README.md`, `src/index.ts`, `src/protocol/mcp-server.ts`, `src/utils/tor-fetch.ts`, `src/hudsonrock/index.ts`

## Preflight Findings Disposition
- **Preflight Summary:** `0` critical, `0` high, `0` medium, `0` info findings.

## Functionality, Network & Caveats
- Genuine stdio MCP server (`@modelcontextprotocol/sdk`) exposing 66 defensive threat intelligence and OSINT tools across 16 data providers (HIBP, IntelligenceX, ransomware.live/RansomLook, abuse.ch ThreatFox/URLhaus/MalwareBazaar, AlienVault OTX, AbuseIPDB, GreyNoise, Pulsedive, Hudson Rock, Vulners, Hybrid Analysis, PhishTank, blockchain explorers, CIRCL onion lookup, and Tor `.onion` fetch).
- `src/utils/tor-fetch.ts` enforces `.onion`-only URLs (`http:`/`https:`), uses `socks5h://` to prevent local DNS leaks, rate-limits requests (3s), and caps response bodies at 10 MB.
- **Caveat:** Connects to external threat-intelligence APIs and optionally routes `.onion` requests through a local Tor SOCKS5 daemon (`127.0.0.1:9050`). Users must ensure authorized defensive security use and keep optional API keys scoped appropriately.
