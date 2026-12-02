# Spotify MCP Server (v1.0.0)

Control Spotify playback, search tracks/artists/playlists, and manage albums and playlists via MCP.

## Prerequisites

- Node.js `>=26.8.1`
- Spotify Premium account (required for playback endpoints)
- A Spotify Developer application with a localhost/loopback redirect URI (e.g., `http://127.0.0.1:8888/callback`)

## Installation & Build

```bash
git clone https://github.com/marcelmarais/spotify-mcp-server.git
cd spotify-mcp-server
npm ci
npm run build
```

Configure `spotify-config.json` with your `clientId`, `clientSecret`, and `redirectUri`, then run `npm run auth` before launching `node build/index.js` in your MCP client.
