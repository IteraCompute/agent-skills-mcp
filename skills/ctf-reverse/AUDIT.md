# Security & Quality Audit — CTF Reverse Engineering

- **Upstream**: `ljagiello/ctf-skills` (`ctf-reverse`)
- **Pinned Commit**: `dc851bc2769c118bc3445fc002ea0c7bc002d3e7`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-10`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (`ctf-reverse/` + `LICENSE`): `24` files (`535,137` bytes)
- Findings (`ctf-reverse/`): `critical: 0`, `high: 0`, `medium: 1`, `info: 0`
  - `[MEDIUM] shell-exec-call` (`languages-platforms.md:317`): Documentation grep pattern `# Check JS for child_process.spawn or ffi-napi calls` inside Electron ASAR reversing walkthrough.
- Full upstream repo scan (`ljagiello/ctf-skills`): `301` files (`critical: 9`, `high: 19` in sibling directories `ctf-ai-ml`, `ctf-malware`, `ctf-web`, `ctf-forensics`, `ctf-pwn`, `evals/fixtures/` — none of which are vendored here).

## AI Security & Quality Review

- **Inspected Files**:
  - `SKILL.md` (197 lines), `LICENSE` (MIT)
  - `languages-platforms.md` (Electron ASAR / native binary extraction notes), `tools-mcp.md` (IDA/Ghidra/JADX MCP integration guide), `anti-analysis.md`, `anti-analysis-ctf.md`
  - Targeted scan across all 23 Markdown files in `ctf-reverse/` for `curl|wget|bash|sh|powershell|webhook|token|password|secret`.
- **Content & Safety Findings**:
  - `ctf-reverse` consists purely of technical reverse-engineering Markdown playbooks (zero bundled executable scripts).
  - No hidden prompt overrides, no credential harvesting, and no unpinned `curl | sh` remote script execution pipes (`SKILL.md:22` references building `pycdc` from Git source via standard `git clone` + `cmake` + `make`).
- **Operational Scope & Caveats**:
  - Techniques such as dynamic instrumentation (`Frida`, `GDB`), `LD_PRELOAD` tracing, and binary patching must only be used on authorized CTF binaries, owned executables, or isolated sandboxes.
  - `SKILL.md:75-81` references sibling skills (`/ctf-pwn`, `/ctf-web`, etc.) that are intentionally excluded from this repository.
