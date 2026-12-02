# darknet-mcp-server Setup

Requires Node.js >= 18 (or Bun). Free sources (ransomware trackers, GreyNoise Community, OTX, blockchain, CIRCL onion lookup) work without API keys.

## Run with npx
```bash
npx -y darknet-mcp-server@0.1.1
```

## Optional Environment Variables
- `HIBP_API_KEY`, `INTELX_API_KEY`, `ABUSEIPDB_API_KEY`, `ABUSECH_AUTH_KEY`, `OTX_API_KEY`, `PULSEDIVE_API_KEY`, `HUDSONROCK_API_KEY`, `VULNERS_API_KEY`, `HYBRID_API_KEY`, `PHISHTANK_API_KEY`: Unlock or raise rate limits for corresponding providers.
- `TOR_SOCKS_HOST` (default `127.0.0.1`), `TOR_SOCKS_PORT` (default `9050`): Required only for `.onion` tools when running a local Tor daemon (`brew install tor` or `docker run -d -p 9050:9050 dperson/torproxy`).
