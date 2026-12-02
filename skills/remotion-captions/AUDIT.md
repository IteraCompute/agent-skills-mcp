# Security & Quality Audit — Remotion Captions

- **Upstream**: `remotion-dev/skills` (`skills/remotion-captions`)
- **Pinned Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`16,878` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `10b5cd071dbddba63e0cf14f651a0dea529eae53`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `agents/openai.yaml`, `assets/remotion-icon.svg`, `display-captions.md`, `import-srt-captions.md`, `transcribe-captions.md`.
- **Preflight Findings**: None reported (`0` critical/high/medium/info); manual review confirmed no prompt injection, secret exfiltration, or obfuscated scripts.
- **Permissions / Env Vars**: Requires Node.js/package manager (`npx`/`bunx`/`yarn`/`pnpm`) and local GPU/WebGPU access for Whisper transcription; no secrets or env vars required.
- **Caveats**: Upstream repo has `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`). Transcription workflow downloads Whisper models and installs `@remotion/captions`, `@remotion/whisper-webgpu`, `@huggingface/transformers`, and `mediabunny`.
