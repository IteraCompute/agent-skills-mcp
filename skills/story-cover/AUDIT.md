# Security & Quality Audit — Story Cover Generator

- **Upstream**: `zenstory-ai/oh-story-claudecode` (`skills/story-cover`)
- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`27,558` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `story-cover`

- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `references/api-fallback.md`
- **Preflight Findings**: None (`0 critical / 0 high / 0 medium / 0 info`).
- **Behavior & Safety**: Documentation-only skill (no bundled executable scripts). Builds structured Chinese web-novel cover prompts tailored to target platforms (Fanqie, Qidian, Qimao, Jinjiang) and genres. Prefers built-in host image generation tools (`image_gen` / `generate_image`) without touching external APIs; only uses `references/api-fallback.md` (`curl` + `jq` + `base64` to `$GPT_IMAGE_BASE_URL/images/generations` or `/edits`) when no built-in generator exists or the user requests API mode. Shell snippets safely quote arguments via `jq -n --arg` and `--form-string` and validate output before decoding.
- **Permissions / Env Vars**: `GPT_IMAGE_API_KEY` (required only for API fallback), optional `GPT_IMAGE_BASE_URL`, `GPT_IMAGE_MODEL`, `GPT_IMAGE_SIZE`; optional CLI bins `curl`, `jq`, `base64`, and `magick`/`sips` for platform upload resizing.
- **Caveats**: Invoking the API fallback incurs image-generation API usage against the user's configured key; prompt-only mode requires no API key or external binaries.
