# Security & Quality Audit — IDA Pro MCP Server (ida-mcp-rs)

- **Upstream**: `blacktop/ida-mcp-rs` (`.`)
- **Pinned Commit**: `7a81b9a41d3c7d7b7c62547929b8c46f38a5c54a`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `114` (`2,220,281` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

## Security Audit: `ida-mcp-rs`

- **Pinned Commit:** `7a81b9a41d3c7d7b7c62547929b8c46f38a5c54a`
- **Verdict:** `PASS`
- **Inspected Files:** `Cargo.toml`, `README.md` (lines 1-350), `src/dsc.rs` (lines 380-488), `src/ida/pool.rs` (lines 1-120), `src/crash_guard.rs`, `src/bin/gen_tools_doc.rs`.
- **Preflight Findings Disposition:**
  - `medium` (`shell-exec-call`, `src/dsc.rs:418` and `src/dsc.rs:463`): Benign unit-test fixtures inside `#[test] fn script_injection_escaped()` and `#[test] fn add_dylib_script_injection_escaped()` verifying that `escape_python_string()` properly escapes quotes to prevent Python injection.
  - `medium` (`shell-exec-call`, `src/ida/pool.rs:18`): `use rmcp::transport::child_process::TokioChildProcess;` is used by `WorkerPool` to spawn isolated IDA worker child processes via the official `rmcp` Rust SDK.
- **Security & Architecture Review:**
  - Genuine headless IDA Pro 9.5 MCP server (`version = "9.5.0"`, MIT) with crash-isolated FFI (`CrashGuard`), Apple `dyld_shared_cache` support, Hex-Rays decompilation, and optional IDAPython `run_script`.
- **Required Env Vars & Caveats:**
  - Requires a licensed IDA Pro 9.5 installation matching host architecture, plus `IDADIR` / `PATH` (Windows), `DYLD_LIBRARY_PATH` (macOS), or `LD_LIBRARY_PATH` (Linux) when IDA libraries are not in default paths.
