# Security & Quality Audit — Hugging Face Spaces

- **Upstream**: `huggingface/skills` (`skills/huggingface-spaces`)
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55`
- **License**: `Apache-2.0`
- **Category**: `ai-ml-model-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `15` (`154,744` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 4`

## AI Security & Quality Review

## Audit Summary

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `6d0f08581306e0bf1e5570ba3976de3d39a14c55` (`Apache-2.0`)
- **Inspected Files**: `SKILL.md`, `README.md`, `references/3d-cuda-extensions.md`, `references/3d-models.md`, `references/debugging.md`, `references/buckets.md`, `references/zerogpu.md`, `references/requirements.md`, `references/inference-providers.md`.
- **Preflight Disposition**: `4` high and `4` medium findings reviewed and cleared as benign documentation snippets:
  - `references/3d-cuda-extensions.md:49,67` and `references/3d-models.md:154,189` (`shell-exec-call`): Illustrative `os.system(...)` snippets documenting how existing 3D Spaces (`Hunyuan3D`, `Stable Fast 3D`) compile vendored C++/CUDA extensions inside the Space container; the skill explicitly recommends prebuilt wheels over JIT `os.system` compilation.
  - `references/debugging.md:171,172,173,191` (`sensitive-credential-path`): Last-resort dev-mode SSH setup instructions guiding users to generate a dedicated `~/.ssh/hf_dev` keypair, upload only `~/.ssh/hf_dev.pub` to `huggingface.co/settings/keys`, and connect to `<ns>-<space>@ssh.hf.space`. No private-key reading or exfiltration occurs.
- **Required Permissions & Env Vars**: Requires `huggingface_hub` CLI (`hf auth login` or `HF_TOKEN`) to create/upload/manage Spaces, optional Space secrets (`hf spaces secrets set`), and paid plan / PRO for dedicated hardware, buckets, or dev-mode SSH.
- **Caveats**: `references/3d-models.md` includes third-party GitHub release wheel URLs (`adithyaxx`, `LDYang694`) as examples from upstream `microsoft/TRELLIS.2` Spaces—verify live official Space files before pinning external wheels. `references/debugging.md` uses `StrictHostKeyChecking=accept-new` for SSH dev mode. `references/buckets.md` warns against writing PII to public buckets.
