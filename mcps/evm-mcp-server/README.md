# EVM MCP Server Setup

`@mcpdotdirect/evm-mcp-server` (`2.0.4`) gives AI agents 22 tools and 10 prompts across 60+ EVM networks for querying blocks/balances, resolving ENS names, fetching ABIs, and interacting with smart contracts.

## Client Configuration (`npx`)

For read-only blockchain queries, no private key is needed:

```json
{
  "mcpServers": {
    "evm-mcp-server": {
      "command": "npx",
      "args": ["-y", "@mcpdotdirect/evm-mcp-server@2.0.4"],
      "env": {
        "ETHERSCAN_API_KEY": "your-etherscan-api-key-optional"
      }
    }
  }
}
```

## Optional Write & Wallet Configuration

To enable token transfers, approvals, contract writes, or signing, add `EVM_PRIVATE_KEY` or `EVM_MNEMONIC` (and optional `EVM_ACCOUNT_INDEX`) to `env`. Use a dedicated low-balance or testnet key and avoid exposing `--http` mode (`0.0.0.0:3001`) on untrusted networks.
