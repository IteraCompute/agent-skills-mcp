# Security & Quality Audit — Distilly

- **Upstream**: `titanwings/distilly` (`.`)
- **Pinned Commit**: `0afc45c29c360ba7bc8260f1bb0bf34e9155f4fa`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `133` (`1,891,350` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `0afc45c29c360ba7bc8260f1bb0bf34e9155f4fa`  
**Preflight Disposition**: `0 critical, 0 high, 0 medium, 0 info` findings.

### Inspected Files
- `SKILL.md`, `README.md`, `package.json`, `bin/distilly.mjs`
- `prompts/flows/{owner,sources,create,celebrity_research,evolve,manage}.md`, `prompts/owner/intake.md`
- `tools/{credentials,owner_profile,owner_sources,skill_writer,install_distilly,feishu_auto_collector,feishu_browser,dingtalk_auto_collector,slack_auto_collector,email_parser}.py`
- `tools/research/{xquik_public_posts,transcribe_audio,quality_check}.py`, `tools/research/download_subtitles.sh`

### Security Assessment & Caveats
- **Credential Hygiene**: `tools/credentials.py` and `SKILL.md` prohibit sending secrets in chat; `--setup`/`--login` enforce `sys.stdin.isatty()` and store secrets in OS keyring or `0600` files (`~/.distilly/*_config.json`), or read env vars (`FEISHU_APP_ID`, `FEISHU_APP_SECRET`, `FEISHU_USER_ACCESS_TOKEN`, `FEISHU_REFRESH_TOKEN`, `DINGTALK_APP_KEY`, `DINGTALK_APP_SECRET`, `SLACK_BOT_TOKEN`, `XQUIK_API_KEY`, `OPENAI_API_KEY`). `owner_profile.py` rejects profiles matching common secret patterns.
- **Local Discovery & Host Writes**: `owner_sources.py` scans host configs (`~/.claude.json`, `~/.codex/config.toml`, `~/.cursor/mcp.json`, `~/.hermes/config.yaml`, `~/Downloads`) by name only and requires user confirmation before reading. `owner_profile.py` updates `~/.claude/CLAUDE.md` or OpenClaw `USER.md` between markers with `--dry-run` and automatic backups.
- **Optional External/Browser Actions**: `feishu_browser.py` and `dingtalk_auto_collector.py` can reuse the local Chrome profile via Playwright; `xquik_public_posts.py` queries `xquik.com` (metered, `XQUIK_API_KEY`); `transcribe_audio.py` and `download_subtitles.sh` invoke `yt-dlp` and optional OpenAI Whisper API. No hidden exfiltration or obfuscated execution found.
