# Security & Quality Audit — Using Git Worktrees

- **Upstream**: `obra/superpowers` (`skills/using-git-worktrees`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`6,813` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Candidate:** `using-git-worktrees` (`obra/superpowers`)
- **Pinned Commit:** `22f0b463e7a5e579904dd6211a520321035526f7`
- **Verdict:** `PASS`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (verified clean on manual inspection).
- **Inspected Files:** `SKILL.md`.
- **Findings & Disposition:** Pure Markdown workflow instructing agents to detect linked worktrees or git submodules, request explicit user consent before creating a fallback `git worktree`, verify `.worktrees`/`worktrees` is ignored in `.gitignore`, and run standard local dependency setup and baseline tests. No bundled scripts, remote fetches, credential access, or concealment directives.
- **Permissions / Env Vars:** Requires local `git` and standard project build/test CLI permissions when executed by the agent.
- **Caveats:** Step 2 auto-detects and suggests running project setup commands (`npm install`, `cargo build`, `pip install`, `poetry install`, `go mod download`) inside the isolated worktree.
