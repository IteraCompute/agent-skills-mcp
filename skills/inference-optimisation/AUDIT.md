# Security & Quality Audit — Inference Optimisation

- **Upstream**: `sybil-solutions/inference-optimisation-skill` (`skills/inference-optimisation`)
- **Pinned Commit**: `fda968e7fc1996aa23c67139c755fe541c9d4be0`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2026 Sybil Solutions contributors)
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-06`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `17` repository files (`69,541` bytes), `14` vendored skill files
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## Line-by-Line Inspection Notes

Inspected `SKILL.md` (lines 1–166), `scripts/bench.py` (lines 1–262), `scripts/ceiling.py` (lines 1–51), `scripts/mem.sh` (lines 1–31), `scripts/queue.sh` (lines 1–14), all 5 `references/*.md` files, all 3 `examples/*.json` files, and `LICENSE`:

1. **Prompt & Instruction Safety**: `SKILL.md` and `references/` define a rigorous, evidence-based local LLM serving hill-climbing loop (baseline measurement, theoretical ceiling calculation, one-change-per-experiment A/B controls, memory watchdog, long-context needle retrieval, and clean-checkout acceptance gates). Explicitly prohibits embedding passwords or leaking credentials/paths in published bundles (`SKILL.md:102`, `references/publishing.md:54`, `scripts/mem.sh:7`). Contains zero prompt-injection directives or hidden Unicode characters.
2. **Script & Network Scope**:
   - `scripts/bench.py` uses Python standard library only (`urllib.request`, `subprocess`, `json`) to send benchmark prompts to the user-specified `base_url` (default `http://127.0.0.1:8000`) and optionally invoke the user-configured `launch`, `stop`, and `memory.probe` commands from the local run config JSON; appends results solely to local `ledger.jsonl`.
   - `scripts/ceiling.py` is pure offline JSON arithmetic using Python standard library only.
   - `scripts/mem.sh` reads `docker top`, `docker inspect`, `nvidia-smi`, or `/proc/<pid>/fdinfo` + cgroup `memory.stat` to report container GPU + RSS bytes; contains no credentials or outbound calls.
   - `scripts/queue.sh` uses `flock` on `/tmp/inference-hillclimb.lock` (or `QUEUE_LOCK`) to serialize `bench.py` invocations across configs.
3. **License Compliance**: Permissive `MIT` license verified in repository root `LICENSE` and vendored alongside `SKILL.md`.

## Required Capabilities

- Python 3 (stdlib only) for `bench.py` and `ceiling.py`; Bash/`flock` and `docker`/`nvidia-smi` (optional) when running `queue.sh` or `mem.sh` against containerized local model servers.
