# Security & Quality Audit — EVM MCP Server

- **Upstream**: `mcpdotdirect/evm-mcp-server` (`.`)
- **Pinned Commit**: `128ac3d4b1ea96084d55a9578306d017006e709d`
- **License**: `MIT`
- **Category**: `blockchain-web3`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `31` (`228,624` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security Audit: evm-mcp-server (`PASS_WITH_NOTES`)

- **Pinned Commit:** `128ac3d4b1ea96084d55a9578306d017006e709d`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `README.md`, `bin/cli.js`, `src/index.ts`, `src/server/server.ts`, `src/server/http-server.ts`, `src/core/services/wallet.ts`, `src/core/services/abi.ts`.
- **Preflight Findings Disposition:**
  - `[MEDIUM] shell-exec-call` at `bin/cli.js:5`: Verified safe; `spawn('node', [scriptPath], { stdio: 'inherit', shell: false })` launches the local build artifact with `shell: false`.
- **Required Permissions & Env Vars:** Read-only RPC/ENS/balance tools require no secrets. Optional `ETHERSCAN_API_KEY` enables automatic ABI fetching via `api.etherscan.io/v2/api`. Optional `EVM_PRIVATE_KEY` or `EVM_MNEMONIC` (+ `EVM_ACCOUNT_INDEX`) enables on-chain transfers, contract writes, and message/EIP-712 signing.
- **Caveats:** When wallet credentials are configured, tool calls can sign messages or broadcast irreversible on-chain transactions. Optional `--http` mode (`src/server/http-server.ts`) binds `0.0.0.0:3001` without authentication and must not be exposed publicly. Created new category `blockchain-web3`.
