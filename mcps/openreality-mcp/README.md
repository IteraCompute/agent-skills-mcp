# Open Reality MCP Server (`openreality-mcp`)

Model Context Protocol (MCP) server for Open Reality OS: turn handheld phone video or splats into queryable 3D scenes, run spatial measurements and path planning, invoke scene agents, and export robotics training/simulation datasets (`openreality`, `groot_lerobot_v2`, `isaac_usd`, `mujoco_mjcf`).

- **Upstream**: [`reality-opened/openreality` (`mcp/`)](https://github.com/reality-opened/openreality/tree/main/mcp)
- **npm Package**: `openreality-mcp@0.4.0`
- **License**: `BSD-2-Clause`
- **Category**: `spatial-3d-robotics`

## Key Capabilities

- **Workspace & Ingest**: `workspace_list_scenes`, `workspace_upload_video` (<= 1 GB), `workspace_upload_recording`, `workspace_upload_splat` (`.ply`/`.spz`), `workspace_job_wait`.
- **Deterministic Spatial Tools**: `scene_card`, `scene_list_objects`, measurements, planes, navigation path planning, and metric-anchor calibration (`scene_anchor`).
- **Robotics & Simulation Exports**: `export_manifest`, `export_prepare`, `export_mujoco`, and `artifact_fetch` (with Zip Slip path-traversal protection writing artifacts safely to disk).
- **Offline Simulator & Self-Hosting**: Supports `openreality-mcp simulator` for offline development (`OPENREALITY_URL=http://127.0.0.1:8973 OPENREALITY_TOKEN=sim-token`) or pointing `OPENREALITY_URL` at a self-hosted GPU/Modal deployment.

## Configuration

The audited `mcp.json` pins `openreality-mcp@0.4.0` over `stdio`. Supply `OPENREALITY_TOKEN` (from `openreality-mcp login --token ...` or interactive `npx -y openreality-mcp@0.4.0 login`), or set `OPENREALITY_URL` to a local simulator or self-hosted broker.
