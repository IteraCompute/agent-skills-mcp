# @openbnb/mcp-server-airbnb Setup

Requires Node.js >= 18. No API keys are required.

## Run with npx
```bash
npx -y @openbnb/mcp-server-airbnb@0.3.0
```

## Optional Environment Variables
- `IGNORE_ROBOTS_TXT`: Set to `"true"` to bypass `robots.txt` checks for testing (default `"false"`).
- `DISABLE_GEOCODING`: Set to `"true"` to disable Photon/Nominatim geocoding calls and send location queries directly to Airbnb (default `"false"`).
