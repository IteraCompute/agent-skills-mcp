# MATLAB MCP Server Setup

Official MathWorks MCP server (`BSD-2-Clause`, audited at commit `b12134ef93240ac3fbfba1f46c74ac95d7015ff8`).

## Prerequisites
- Locally installed **MATLAB R2021a or later** (added to `PATH` or configured via `MW_MCP_SERVER_MATLAB_ROOT`).
- Download the release binary from GitHub Releases or build from source at the pinned commit:
  ```sh
  go install github.com/matlab/matlab-mcp-server/cmd/matlab-mcp-server@b12134ef93240ac3fbfba1f46c74ac95d7015ff8
  ```

## Configuration
Add the binary path to your MCP client configuration. Passing `--disable-telemetry=true` disables anonymized usage telemetry.

### Key Environment Variables / Flags
- `MW_MCP_SERVER_MATLAB_ROOT` (`--matlab-root`): Path to MATLAB installation directory (without `/bin`).
- `MW_MCP_SERVER_INITIAL_WORKING_FOLDER` (`--initial-working-folder`): Starting directory for MATLAB.
- `MW_MCP_SERVER_DISABLE_TELEMETRY` (`--disable-telemetry=true`): Opt out of anonymized OpenTelemetry collection.
