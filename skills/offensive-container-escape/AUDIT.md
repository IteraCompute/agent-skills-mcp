# Security & Quality Audit — Offensive Container Escape & Breakout

- **Upstream**: `SnailSploit/Claude-Red` (`Skills/container/offensive-container-escape`)
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530`
- **License**: `MIT`
- **Category**: `penetration-testing-red-team`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`22,411` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6196ba7464662de34e8744d359f175d1a7bca530` (`SnailSploit/Claude-Red`)
- **Inspected Files**: `SKILL.md` (672 lines, 22,411 bytes; no executable scripts or hooks).
- **Preflight Disposition**: 7 high findings (`sensitive-credential-path` at `SKILL.md:127, 139, 219, 314, 363, 506, 639`). All reference `/etc/shadow` inside illustrative privileged-mount, Docker-socket, `ptrace`, `open_by_handle_at`, and `CVE-2024-21626` Markdown examples; none are executed automatically or exfiltrated. Paired with MITRE ATT&CK `T1611` and a `Detection / Defender View` section including Falco rules.
- **Required Permissions / Env Vars**: None required by the skill file; manual lab/engagement testing relies on container runtime access and Linux diagnostic utilities (`capsh`, `nsenter`).
- **Caveats**: Line 52 shows an unpinned `curl -sL https://github.com/stealthcopter/deepce/raw/main/deepce.sh -o deepce.sh` download example, and lines 135/414/470 contain placeholder `ATTACKER_IP` reverse-shell snippets. Use strictly in authorized pentests or isolated labs, and pin/verify any third-party tools before running.
