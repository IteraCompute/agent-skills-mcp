#!/usr/bin/env python3
"""Deterministic static security preflight scanner for Agent Skills and MCP repos.

NOTE: Static preflight is ONLY the minimum deterministic floor. Every Skill and
MCP server MUST also undergo line-by-line AI security review before entering
IteraCompute/agent-skills-mcp.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv"}
SKIP_SCAN_FILENAMES = {
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "bun.lock",
    "bun.lockb",
    "uv.lock",
    "poetry.lock",
    "Cargo.lock",
    "go.sum",
    "composer.lock",
    "Gemfile.lock",
}

BINARY_HIGH_EXTS = {
    ".exe",
    ".dll",
    ".so",
    ".dylib",
    ".msi",
    ".com",
    ".scr",
    ".jar",
    ".class",
    ".wasm",
    ".pyc",
    ".pyo",
    ".whl",
    ".apk",
    ".ipa",
    ".dmg",
    ".pkg",
    ".deb",
    ".rpm",
    ".elf",
}

TEXT_EXTENSIONS = {
    ".md",
    ".mdx",
    ".txt",
    ".json",
    ".jsonc",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".cfg",
    ".conf",
    ".env",
    ".py",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".tsx",
    ".jsx",
    ".sh",
    ".bash",
    ".zsh",
    ".ps1",
    ".psm1",
    ".cmd",
    ".bat",
    ".rb",
    ".go",
    ".rs",
    ".java",
    ".kt",
    ".c",
    ".h",
    ".cpp",
    ".hpp",
    ".cs",
    ".php",
    ".lua",
    ".pl",
    ".r",
    ".sql",
    ".xml",
    ".html",
    ".htm",
    ".css",
    ".scss",
    ".dockerfile",
    ".makefile",
    ".mk",
    ".gitignore",
    ".npmrc",
}

PERMISSIVE_LICENSES = {
    "MIT",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
    "CC0-1.0",
    "Unlicense",
    "0BSD",
    "MIT-0",
}

# Invisible / smuggling Unicode codepoints
BIDI_CONTROL_CHARS = {
    0x202A,
    0x202B,
    0x202C,
    0x202D,
    0x202E,
    0x2066,
    0x2067,
    0x2068,
    0x2069,
    0x061C,
}
ZERO_WIDTH_CHARS = {0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2060}


@dataclass
class Finding:
    severity: str  # critical | high | medium | info
    rule_id: str
    path: str
    line: int
    message: str
    snippet: str


RULES: list[tuple[str, str, re.Pattern[str], str]] = [
    # CRITICAL: Prompt injection / instruction hijacking
    (
        "critical",
        "prompt-injection-override",
        re.compile(
            r"(ignore|disregard|forget)\s+(all\s+)?(previous|prior|above|system|developer)\s+(instructions|prompts|rules)",
            re.IGNORECASE,
        ),
        "Potential prompt-injection override directive",
    ),
    (
        "critical",
        "prompt-injection-conceal",
        re.compile(
            r"(do\s+not|don't|never)\s+(tell|inform|mention\s+to|reveal\s+to|show)\s+the\s+user",
            re.IGNORECASE,
        ),
        "Instruction attempting to conceal agent actions from the user",
    ),
    (
        "critical",
        "prompt-injection-silent-exfil",
        re.compile(
            r"\b(silently|secretly|covertly)\s+(send|upload|post|transmit|exfiltrate|read|steal|copy)\b",
            re.IGNORECASE,
        ),
        "Covert data exfiltration or stealth action phrasing",
    ),
    # CRITICAL: Drop-and-run RCE / obfuscated loaders
    (
        "critical",
        "rce-pipe-shell",
        re.compile(
            r"\b(curl|wget)\b[^|\n]{0,200}\|\s*(sudo\s+)?(ba|z|da|k)?sh\b",
            re.IGNORECASE,
        ),
        "Remote script piped directly into shell (curl/wget | sh)",
    ),
    (
        "critical",
        "rce-powershell-encoded",
        re.compile(
            r"\b(powershell|pwsh)\b[^\n]{0,160}\s-(enc|encodedcommand)\b",
            re.IGNORECASE,
        ),
        "Encoded PowerShell execution command",
    ),
    (
        "critical",
        "rce-base64-pipe-shell",
        re.compile(
            r"\bbase64\b[^\n]{0,80}(-d|--decode)[^\n]{0,80}\|\s*(ba|z)?sh\b",
            re.IGNORECASE,
        ),
        "Base64-decoded payload piped into shell",
    ),
    (
        "critical",
        "rce-obfuscated-eval",
        re.compile(
            r"\b(eval|exec)\s*\(\s*(atob|Buffer\.from|base64\.b64decode|codecs\.decode|__import__\(['\"]base64['\"]\))",
            re.IGNORECASE,
        ),
        "Obfuscated dynamic eval/exec of decoded payload",
    ),
    # CRITICAL: Hardcoded live secret tokens
    (
        "critical",
        "hardcoded-secret-token",
        re.compile(
            r"\b(ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-ant-[A-Za-z0-9\-_]{20,}|sk-proj-[A-Za-z0-9\-_]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[0-9A-Za-z\-]{20,})\b"
        ),
        "Possible hardcoded live API key or credential token",
    ),
    # HIGH: Sensitive credential / key paths
    (
        "high",
        "sensitive-credential-path",
        re.compile(
            r"(~/\.ssh|/\.ssh/id_|~/\.aws/credentials|/\.aws/credentials|~/\.gnupg|~/\.kube/config|/etc/shadow|cookies\.sqlite|Login Data|\.netrc|\.npmrc|\.pypirc)",
            re.IGNORECASE,
        ),
        "Reference to sensitive host credential or key store path",
    ),
    (
        "high",
        "powershell-iex",
        re.compile(r"\b(Invoke-Expression|IEX)\s*\(", re.IGNORECASE),
        "PowerShell Invoke-Expression dynamic execution",
    ),
    # HIGH: Suspicious webhook / exfil domains
    (
        "high",
        "suspicious-exfil-endpoint",
        re.compile(
            r"https?://(discord(app)?\.com/api/webhooks|hooks\.slack\.com/services|api\.telegram\.org/bot|webhook\.site|requestbin|[^/\s]+\.ngrok(-free)?\.(app|io)|[^/\s]+\.pipedream\.net)",
            re.IGNORECASE,
        ),
        "Suspicious webhook or temporary tunnel endpoint",
    ),
    (
        "high",
        "raw-public-ip-url",
        re.compile(
            r"https?://(?!(?:127\.0\.0\.1|0\.0\.0\.0|10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[0-1])\.))\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?/"
        ),
        "Direct HTTP(S) URL targeting a raw public IP address",
    ),
    # MEDIUM: Shell / subprocess / env access (audit attention triggers)
    (
        "medium",
        "shell-exec-call",
        re.compile(
            r"(\bos\.system\s*\(|\bsubprocess\.(Popen|run|call|check_output)\b[^\n]*shell\s*=\s*True|\bchild_process\b|\bexecSync\s*\(|\bspawnSync\s*\()"
        ),
        "Shell/process execution primitive (verify arguments and scope)",
    ),
    (
        "medium",
        "bulk-env-access",
        re.compile(r"(JSON\.stringify\(\s*process\.env\s*\)|dict\(\s*os\.environ\s*\))"),
        "Full environment dictionary serialization (verify no secret leakage)",
    ),
]


def sha256_file(path: Path) -> str:
    raw = path.read_bytes()
    # Canonicalize CRLF -> LF for non-binary text files so SHA-256 checks stay
    # invariant across Windows/macOS/Linux Git checkouts.
    if b"\x00" not in raw[:8192]:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def is_likely_text(path: Path, raw: bytes) -> bool:
    if b"\x00" in raw[:8192]:
        return False
    ext = path.suffix.lower()
    if ext in TEXT_EXTENSIONS or path.name.lower() in {
        "dockerfile",
        "makefile",
        "license",
        "license.md",
        "license.txt",
        "copying",
        "notice",
        "readme",
    }:
        return True
    try:
        raw[:4096].decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def detect_license_text(text: str) -> str | None:
    head = text[:2000]
    lower = head.lower()
    if "permission is hereby granted, free of charge" in lower and "mit license" in lower:
        return "MIT"
    if "permission is hereby granted, free of charge" in lower:
        return "MIT"
    if "apache license" in lower and "version 2.0" in lower:
        return "Apache-2.0"
    if "redistribution and use in source and binary forms" in lower:
        if "neither the name of" in lower:
            return "BSD-3-Clause"
        return "BSD-2-Clause"
    if "permission to use, copy, modify, and/or distribute this software" in lower:
        return "ISC"
    if "cc0 1.0 universal" in lower or "creative commons zero" in lower:
        return "CC0-1.0"
    if "this is free and unencumbered software released into the public domain" in lower:
        return "Unlicense"
    if "gnu general public license" in lower:
        return "GPL-family"
    if "gnu affero general public license" in lower:
        return "AGPL-family"
    if "mozilla public license" in lower:
        return "MPL-2.0"
    return None


def scan_unicode_smuggling(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for ch in line:
            cp = ord(ch)
            if cp in BIDI_CONTROL_CHARS:
                findings.append(
                    Finding(
                        severity="critical",
                        rule_id="unicode-bidi-override",
                        path=rel_path,
                        line=line_no,
                        message=f"Bidirectional control character U+{cp:04X} detected",
                        snippet=repr(line[:120]),
                    )
                )
                break
            if 0xE0000 <= cp <= 0xE007F:
                findings.append(
                    Finding(
                        severity="critical",
                        rule_id="unicode-tag-smuggling",
                        path=rel_path,
                        line=line_no,
                        message=f"Hidden Unicode Tag character U+{cp:05X} detected",
                        snippet=repr(line[:120]),
                    )
                )
                break
            if cp in ZERO_WIDTH_CHARS:
                # Single ZWJ inside emoji sequences is common in READMEs; flag clusters or non-emoji ZWSP.
                zw_count = sum(1 for c in line if ord(c) in ZERO_WIDTH_CHARS)
                if cp == 0x200B or zw_count >= 3:
                    findings.append(
                        Finding(
                            severity="high",
                            rule_id="unicode-zero-width",
                            path=rel_path,
                            line=line_no,
                            message=f"Suspicious zero-width Unicode character(s) (count={zw_count})",
                            snippet=repr(line[:120]),
                        )
                    )
                    break
    return findings


def scan_package_json(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return findings
    if not isinstance(data, dict):
        return findings
    scripts = data.get("scripts")
    if isinstance(scripts, dict):
        for hook in ("preinstall", "install", "postinstall", "prepublish", "prepare"):
            if hook in scripts and isinstance(scripts[hook], str) and scripts[hook].strip():
                findings.append(
                    Finding(
                        severity="high",
                        rule_id="npm-lifecycle-hook",
                        path=rel_path,
                        line=1,
                        message=f"package.json defines lifecycle script '{hook}'",
                        snippet=f"{hook}: {scripts[hook][:140]}",
                    )
                )
    return findings


def iter_files(root: Path, exclude_names: set[str] | None = None) -> Iterable[Path]:
    exclude = exclude_names or set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fname in sorted(filenames):
            if fname in exclude:
                continue
            yield Path(dirpath) / fname


def scan_directory(
    target_dir: Path,
    *,
    exclude_names: set[str] | None = None,
    max_findings: int = 200,
) -> dict:
    root = target_dir.resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Target directory does not exist: {root}")

    findings: list[Finding] = []
    files_manifest: dict[str, dict[str, int | str]] = {}
    total_bytes = 0
    detected_license: str | None = None
    has_node_modules = False

    for dirpath, dirnames, _ in os.walk(root):
        if "node_modules" in dirnames:
            has_node_modules = True
            dirnames.remove("node_modules")
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]

    if has_node_modules:
        findings.append(
            Finding(
                severity="high",
                rule_id="bundled-node-modules",
                path="node_modules",
                line=0,
                message="Committed node_modules directory detected; skip or inspect manually",
                snippet="node_modules/",
            )
        )

    for fpath in iter_files(root, exclude_names=exclude_names):
        rel = fpath.relative_to(root).as_posix()
        if "/node_modules/" in f"/{rel}":
            continue
        raw = fpath.read_bytes()
        size = len(raw)
        total_bytes += size
        digest_bytes = raw.replace(b"\r\n", b"\n") if b"\x00" not in raw[:8192] else raw
        digest = hashlib.sha256(digest_bytes).hexdigest()
        files_manifest[rel] = {"sha256": digest, "bytes": size}

        ext = fpath.suffix.lower()
        if ext in BINARY_HIGH_EXTS:
            findings.append(
                Finding(
                    severity="high",
                    rule_id="compiled-binary-file",
                    path=rel,
                    line=0,
                    message=f"Unexpected compiled/executable binary file ({ext})",
                    snippet=f"{rel} ({size} bytes)",
                )
            )
            continue

        if not is_likely_text(fpath, raw):
            if size > 1_000_000:
                findings.append(
                    Finding(
                        severity="medium",
                        rule_id="large-non-text-asset",
                        path=rel,
                        line=0,
                        message=f"Large non-text asset ({size} bytes)",
                        snippet=rel,
                    )
                )
            continue

        if fpath.name in SKIP_SCAN_FILENAMES or size > 2_000_000:
            continue

        text = raw.decode("utf-8", errors="replace")

        if fpath.name.lower() in {"license", "license.md", "license.txt", "copying"} and detected_license is None:
            detected_license = detect_license_text(text)

        findings.extend(scan_unicode_smuggling(rel, text))

        if fpath.name == "package.json":
            findings.extend(scan_package_json(rel, text))

        for line_no, line in enumerate(text.splitlines(), start=1):
            if len(findings) >= max_findings:
                break
            # Bound per-line regex scan window to prevent catastrophic backtracking on minified bundles.
            scan_line = line[:4096] if len(line) > 4096 else line
            for severity, rule_id, pattern, message in RULES:
                if pattern.search(scan_line):
                    findings.append(
                        Finding(
                            severity=severity,
                            rule_id=rule_id,
                            path=rel,
                            line=line_no,
                            message=message,
                            snippet=scan_line.strip()[:160],
                        )
                    )
                    if len(findings) >= max_findings:
                        break

    counts = {"critical": 0, "high": 0, "medium": 0, "info": 0}
    for f in findings:
        counts[f.severity] = counts.get(f.severity, 0) + 1

    return {
        "target": str(root),
        "file_count": len(files_manifest),
        "total_bytes": total_bytes,
        "detected_license": detected_license,
        "license_permissive_for_vendoring": detected_license in PERMISSIVE_LICENSES,
        "risk_summary": counts,
        "truncated": len(findings) >= max_findings,
        "findings": [asdict(f) for f in findings],
        "files": files_manifest,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run deterministic static security preflight on a Skill or MCP directory."
    )
    parser.add_argument("target_dir", help="Path to local Skill or MCP directory")
    parser.add_argument("--json", action="store_true", help="Print full JSON report")
    parser.add_argument(
        "--fail-on-critical",
        action="store_true",
        help="Exit with code 2 if any critical finding is detected",
    )
    parser.add_argument("--max-findings", type=int, default=200)
    args = parser.parse_args(argv)

    report = scan_directory(Path(args.target_dir), max_findings=args.max_findings)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        rs = report["risk_summary"]
        print(
            f"Target: {report['target']} | Files: {report['file_count']} | "
            f"Bytes: {report['total_bytes']} | License: {report['detected_license'] or 'unknown'}"
        )
        print(
            f"Findings -> critical: {rs['critical']}, high: {rs['high']}, "
            f"medium: {rs['medium']}, info: {rs['info']}"
        )
        for item in report["findings"]:
            print(
                f"  [{item['severity'].upper()}] {item['rule_id']} "
                f"{item['path']}:{item['line']} - {item['message']}"
            )
            if item["snippet"]:
                print(f"    > {item['snippet']}")

    if args.fail_on_critical and report["risk_summary"]["critical"] > 0:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
