# Security & Quality Audit — LinkedIn Interviewer

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-interviewer`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2` (`14,523` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-interviewer`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-interviewer`, MIT)
- **Inspected Files:** `SKILL.md` and bundle-level `references/operating-rules.md`, `scripts/memory.py`, and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains only Markdown instructions (`SKILL.md` and `references/question-bank.md`); includes explicit anti-hallucination rules and untrusted-content boundaries (`../../references/untrusted-content.md`). No prompt injection, credential access, or remote execution found.
- **Permissions & Env Vars:** No API keys required. Reads/writes the author's local `story-bank.md` via parent bundle `scripts/memory.py` (`where` / `init`), with explicit guidance never to write private banks into tracked public repositories.
- **Caveats:** Depends on parent-bundle files (`../../references/voice-rules.md`, `../../references/operating-rules.md`, `../../references/precedence.md`, `../../references/story-bank.md`, `../../scripts/memory.py`) when used outside the full `sergebulaev/linkedin-skills` plugin.
