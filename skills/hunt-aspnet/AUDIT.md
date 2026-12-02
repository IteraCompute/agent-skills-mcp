# Security & Quality Audit — Hunt ASP.NET

- **Upstream**: `elementalsouls/Claude-BugHunter` (`skills/hunt-aspnet`)
- **Pinned Commit**: `9fe0cb8964200088444562b40e57e8b020387df4`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`19,858` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Pinned Commit:** `9fe0cb8964200088444562b40e57e8b020387df4`  
**Verdict:** `PASS_WITH_NOTES`  
**Inspected Files:** `SKILL.md` (277 lines, 19,858 bytes; only file in staged directory).  
**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings.  
**Permissions & Env Vars:** None required. Contains copy-pasteable `curl` and Python `requests` probe snippets using placeholder host `https://target.example`.  
**Findings & Caveats:** Documents ASP.NET WebForms, WCF, and SharePoint security testing techniques (ViewState encryption/MAC checks, dual-parser differential probing, `trace.axd`/`elmah.axd` exposure, `.svc` WSDL/MEX enumeration, and Telerik fingerprinting). No prompt injection, hidden beacons, or executable scripts. **Caveats:** Dual-use offensive testing guide restricted to authorized engagements; the example Python probe disables TLS verification (`S.verify = False`) for lab/placeholder testing.
