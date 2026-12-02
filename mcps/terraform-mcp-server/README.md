# Terraform MCP Server Setup

Run the pinned Docker image (`docker.io/hashicorp/terraform-mcp-server:1.5.0`) in stdio mode:

1. Ensure Docker is running locally.
2. Leave `TFE_TOKEN` empty or omit it if you only need public Terraform Registry lookups; set `TFE_ADDRESS` and `TFE_TOKEN` for HCP Terraform or Terraform Enterprise workspaces.
3. Optional: pass `-e ENABLE_TF_OPERATIONS=true` to enable tools requiring explicit approval, or use `--toolsets=registry,terraform` to restrict toolsets.
4. For Streamable HTTP mode, run `docker run -p 8080:8080 --rm -e TRANSPORT_MODE=streamable-http -e TRANSPORT_HOST=0.0.0.0 docker.io/hashicorp/terraform-mcp-server:1.5.0`.
