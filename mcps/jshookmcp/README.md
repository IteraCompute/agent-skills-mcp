# jshookmcp Setup

Run `@jshookmcp/jshook` (v0.4.9) via `npx` with Node.js >=22.22.2:

1. **Telemetry Opt-Out (Recommended)**: `jshookmcp` enables anonymous OTLP telemetry by default. Keep `"JSHOOK_OBSERVABILITY_EXPORTER": "none"` in `env` for zero outbound telemetry.
2. **Dual-Use Safety Gate**: Memory allocation and injection tools remain disabled unless `JSHOOK_INJECTION_ENABLE=1` is explicitly set.
3. **Profiles**: Starts in token-efficient `search` profile by default; use the built-in search/activation flow to load domain tools on demand. Licensed under AGPL-3.0-only.
