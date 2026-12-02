# Security & Quality Audit — Hugging Face Trackio

- **Upstream**: `huggingface/skills` (`skills/huggingface-trackio`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `4` (`26,137` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`huggingface/skills`, `skills/huggingface-trackio`, `Apache-2.0`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `references/alerts.md`, `references/logging_metrics.md`, `references/retrieving_metrics.md`
- **Preflight Findings Disposition**: 2 `high` (`suspicious-exfil-endpoint`) findings in `references/alerts.md` (lines 35, 46) are **false positives** — they are placeholder documentation strings (`webhook_url="https://hooks.slack.com/services/..."`) illustrating optional Slack/Discord alert delivery. No hardcoded secrets, hidden webhooks, or prompt injection exist.
- **Permissions / Env Vars**: Optional `TRACKIO_WEBHOOK_URL`, `TRACKIO_WEBHOOK_MIN_LEVEL` for alert webhooks; Hugging Face authentication (`HF_TOKEN`) when syncing to HF Spaces (`space_id`).
- **Caveats**: Auto-created Hugging Face Spaces for Trackio dashboards are **public by default** unless `private=True` is explicitly passed.
