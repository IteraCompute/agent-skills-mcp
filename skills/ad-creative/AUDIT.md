# Security & Quality Audit — Ad Creative

- **Upstream**: `coreyhaines31/marketingskills` (`skills/ad-creative`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `marketing-advertising`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `14` (`253,830` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `68882ca594fc09dccb6385118df4b06ded66a26e`  
**Inspected Files:** `SKILL.md` (474 lines), `assets/creative-review-template.html` (432 lines), `evals/evals.json` (280 lines), and all 11 files in `references/` (`awareness-headlines.md`, `creative-review-page.md`, `creative-roadmap.md`, `generative-tools.md`, `hook-system.md`, `imessage-video-ads.md`, `meta-creative-formats.md`, `motion-video-ads.md`, `platform-specs.md`, `short-form-video-specs.md`, `static-ad-templates.md`).  

### Security & Quality Assessment
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Content & Template Review:** `assets/creative-review-template.html` parses inert `<script type="application/json">` data via `JSON.parse`, HTML-escapes all rendered fields, and explicitly blocks remote/protocol-relative image URLs via `localImageSource()` to prevent external beaconing when opened locally. Grounding rules strictly prohibit fabricated stats, testimonials, or unsubstantiated health claims.
- **Permissions / Env Vars:** None required by the skill itself; optional generative tool examples in `references/generative-tools.md` cite `$ELEVENLABS_API_KEY` and third-party paid APIs (Gemini, Flux, Ideogram, Veo, Kling, Runway, Seedance, OpenAI TTS, Cartesia).
- **Caveats / Notes:**
  1. `SKILL.md` links to parent-repository CLI tools (`tools/clis/google-ads.js`, etc.) and sibling skills (`ads`, `copywriting`, `customer-research`, `marketing-loops`) not bundled in this skill directory.
  2. Dramatized iOS-native formats (`imessage-video-ads.md`) and health/competitor ads require platform disclosure, substantiation, and legal/trade-dress review before live ad spend.
