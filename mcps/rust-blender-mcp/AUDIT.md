# Security & Quality Audit — Rust Blender MCP

- **Upstream**: `EL4CTEO/rust-blender-mcp`
- **Pinned Commit**: `a54655ba1d94d91bd741008cbd6c3bf3ae7f8e13`
- **Package Version**: `0.5.5` (`@el4cteo/rust-blender-mcp` on npm / `rust-blender-mcp` on crates.io)
- **License**: `Apache-2.0`
- **Category**: `3d-graphics-rendering`
- **Audit Date**: `2026-12-09`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `102` (`2,561,927` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 4`, `info: 0`
  - All 4 `medium` (`shell-exec-call`) hits are benign: `npm/rust-blender-mcp/bin/rust-blender-mcp.js` (`spawnSync` invoking the resolved platform binary from optional dependencies) plus maintainer benchmark/publish scripts (`docs/bench.mjs`, `npm/publish.mjs`).

## AI Security & Quality Review

- **Inspected Files**:
  - `LICENSE` (Apache-2.0), `README.md`, `Cargo.toml`, `crates/server/Cargo.toml`, `npm/rust-blender-mcp/package.json`, `npm/rust-blender-mcp/bin/rust-blender-mcp.js`
  - `crates/server/src/main.rs`, `crates/server/src/assets.rs`, `crates/server/src/setup.rs`, `crates/server/src/sessions.rs`, `crates/server/src/post_worker.py`, `crates/server/extension/__init__.py`
  - `crates/bridge/src/guard.rs`, `crates/bridge/src/ops/exec.rs`, `crates/bridge/src/transport.rs`, plus full URL/network grep across all `crates/**/*.rs` and `crates/**/*.py`.
- **Security & Architecture Review**:
  - **Zero telemetry and zero install hooks**: `npm/rust-blender-mcp/package.json` defines no lifecycle hooks and loads prebuilt platform binaries via exact-version `optionalDependencies` (`0.5.5`).
  - **Guarded Python execution**: `crates/bridge/src/guard.rs` enforces an AST static filter plus runtime restricted `__builtins__` and `guarded_import` hook by default (`--exec guarded`), blocking `os` environment/filesystem access, `subprocess`, `socket`, `ctypes`, `bpy.ops.script`, and `open`; operators can disable Python execution completely (`--exec off`) or forbid mutations (`--read-only`).
  - **Authenticated local IPC**: `crates/bridge/src/transport.rs` defaults to a per-process local IPC socket with a 32-byte CSPRNG hex token verified via `constant_time_eq`. Optional TCP listening (`BMCP_TCP_LISTEN`) is opt-in and warns when bound to non-loopback interfaces.
  - **Audited outbound endpoints**: Network requests in `crates/server/src/assets.rs` connect exclusively to `https://api.polyhaven.com` (CC0 HDRIs/textures/models) with strict asset ID validation, path-traversal checks (`..` / absolute paths rejected), and a 1 GiB file limit. In `crates/server/src/sessions.rs:241`, when installed via `cargo install` without an adjacent native bridge library, the server downloads the version-pinned `bmcp_bridge` binary from `https://github.com/EL4CTEO/rust-blender-mcp/releases/download/v0.5.5/...` once into the user app cache (npm installs bundle the binary alongside the executable).
- **Caveats**:
  - As documented in `guard.rs`, `--exec guarded` reduces accidental misuse but is not a kernel sandbox; use `--exec off` or `--read-only` when handling untrusted prompts.
  - Never expose `BMCP_TCP_LISTEN` on an untrusted network without an SSH tunnel (the handshake token is not TLS-encrypted).
