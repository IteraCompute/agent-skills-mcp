# Google MCP Security Setup

Requires Python >= 3.11 and `uv` (install via `pip install uv` or `brew install uv`), plus Google Cloud authentication (`gcloud auth application-default login` or `GOOGLE_APPLICATION_CREDENTIALS`).

## Install & Run Individual Servers
```bash
uvx --from google-secops-mcp==0.7.1 secops_mcp
uvx --from gti-mcp==0.1.4 gti_mcp
uvx --from scc-mcp==0.1.1 scc_mcp
uvx --from secops-soar-mcp==0.2.0 secops_soar_mcp --integrations CSV,OKTA
```

## Required Environment Variables
- `secops`: `CHRONICLE_PROJECT_ID`, `CHRONICLE_CUSTOMER_ID`, `CHRONICLE_REGION` (do not rely on the built-in sample defaults).
- `gti`: `VT_APIKEY`.
- `scc`: Uses Google Cloud ADC (`GOOGLE_APPLICATION_CREDENTIALS`).
- `secops-soar`: `SOAR_URL`, `SOAR_APP_KEY`.
