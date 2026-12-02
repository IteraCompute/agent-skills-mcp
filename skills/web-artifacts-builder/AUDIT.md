# Security & Quality Audit — Web Artifacts Builder

- **Upstream**: `anthropics/skills` (`skills/web-artifacts-builder`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`46,489` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Audit Verdict:** `PASS`  
**Pinned Commit:** `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/web-artifacts-builder`, Apache-2.0)  
**Preflight Disposition:** `0` critical, `0` high, `0` medium, `0` info findings.  

**Inspected Files:** `SKILL.md`, `scripts/init-artifact.sh`, `scripts/bundle-artifact.sh`, and `tar -tzf` listing of `scripts/shadcn-components.tar.gz`.  

**Security & Quality Assessment:**  
- No prompt injection, hidden instructions, or credential harvesting.  
- `scripts/shadcn-components.tar.gz` contains only standard `components/ui/*.tsx`, `lib/utils.ts`, and `hooks/use-toast.ts` files with clean relative paths.  
- `scripts/bundle-artifact.sh` bundles locally with Parcel and `html-inline` into `bundle.html`.  

**Permissions & Caveats:**  
- Requires Node.js >= 18, bash shell, filesystem write access, and npm registry network access during project initialization (`init-artifact.sh` runs `npm install -g pnpm` if missing and installs `vite`, `tailwindcss`, `@radix-ui/*`, `parcel`, `html-inline`, etc., without lockfile pinning).  
- No API keys or secret environment variables required.
