#!/usr/bin/env python3
"""Validate repository schema, licenses, SHA-256 integrity, and static security gates.

Optionally synchronizes catalog/index.json and README.md catalog tables (`--sync-index`).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

from security_preflight import PERMISSIVE_LICENSES, scan_directory, sha256_file

REPO_ROOT = Path(__file__).resolve().parent.parent
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VALID_VERDICTS = {"PASS", "PASS_WITH_NOTES"}
MCP_ALLOWED_FILES = {"mcp.json", "README.md", "SOURCE.json", "AUDIT.md", "LICENSE"}

SKILLS_START = "<!-- CATALOG:SKILLS:START -->"
SKILLS_END = "<!-- CATALOG:SKILLS:END -->"
MCPS_START = "<!-- CATALOG:MCPS:START -->"
MCPS_END = "<!-- CATALOG:MCPS:END -->"


def _load_json(path: Path, errors: list[str]) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(REPO_ROOT).as_posix()}: invalid JSON ({exc})")
        return None
    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(REPO_ROOT).as_posix()}: JSON root must be an object")
        return None
    return data


def _validate_source_common(
    entry_dir: Path, kind: str, source: dict, errors: list[str]
) -> None:
    rel = entry_dir.relative_to(REPO_ROOT).as_posix()
    slug = entry_dir.name

    required_str = [
        "id",
        "name",
        "kind",
        "summary",
        "upstream_url",
        "pinned_commit",
        "license_spdx",
        "distribution_mode",
    ]
    for field in required_str:
        val = source.get(field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{rel}/SOURCE.json: missing or empty string field '{field}'")

    if source.get("id") != slug:
        errors.append(f"{rel}/SOURCE.json: 'id' ({source.get('id')!r}) must match folder name {slug!r}")
    if source.get("kind") != kind:
        errors.append(f"{rel}/SOURCE.json: 'kind' ({source.get('kind')!r}) must be {kind!r}")

    summary = source.get("summary", "")
    if isinstance(summary, str) and len(summary) > 220:
        errors.append(f"{rel}/SOURCE.json: 'summary' exceeds 220 chars")

    url = source.get("upstream_url", "")
    if isinstance(url, str) and not url.startswith("https://"):
        errors.append(f"{rel}/SOURCE.json: 'upstream_url' must start with https://")

    tags = source.get("tags")
    if not isinstance(tags, list) or not tags or not all(isinstance(t, str) and t.strip() for t in tags):
        errors.append(f"{rel}/SOURCE.json: 'tags' must be a non-empty list of strings")

    rating = source.get("rating_signals")
    if not isinstance(rating, dict):
        errors.append(f"{rel}/SOURCE.json: 'rating_signals' must be an object")

    audit = source.get("audit")
    if not isinstance(audit, dict):
        errors.append(f"{rel}/SOURCE.json: 'audit' must be an object")
    else:
        adate = audit.get("date", "")
        if not isinstance(adate, str) or not DATE_RE.match(adate):
            errors.append(f"{rel}/SOURCE.json: 'audit.date' must be YYYY-MM-DD")
        if audit.get("verdict") not in VALID_VERDICTS:
            errors.append(
                f"{rel}/SOURCE.json: 'audit.verdict' must be one of {sorted(VALID_VERDICTS)}"
            )
        if not isinstance(audit.get("auditor"), str) or not audit["auditor"].strip():
            errors.append(f"{rel}/SOURCE.json: 'audit.auditor' must be a non-empty string")
        if audit.get("preflight_critical") != 0:
            errors.append(f"{rel}/SOURCE.json: 'audit.preflight_critical' must be 0")


def _validate_entry(entry_dir: Path, kind: str, errors: list[str]) -> dict | None:
    rel = entry_dir.relative_to(REPO_ROOT).as_posix()
    slug = entry_dir.name
    if not SLUG_RE.match(slug):
        errors.append(f"{rel}: invalid slug '{slug}' (use lowercase letters, digits, hyphens)")

    source_path = entry_dir / "SOURCE.json"
    audit_path = entry_dir / "AUDIT.md"
    if not source_path.is_file():
        errors.append(f"{rel}: missing required SOURCE.json")
        return None
    if not audit_path.is_file():
        errors.append(f"{rel}: missing required AUDIT.md")

    source = _load_json(source_path, errors)
    if source is None:
        return None

    _validate_source_common(entry_dir, kind, source, errors)
    mode = source.get("distribution_mode")
    license_spdx = source.get("license_spdx", "")
    pinned = source.get("pinned_commit", "")

    if audit_path.is_file():
        audit_text = audit_path.read_text(encoding="utf-8", errors="replace")
        if len(audit_text.strip()) < 80:
            errors.append(f"{rel}/AUDIT.md: audit report is too short to be substantive")
        if isinstance(pinned, str) and pinned and pinned not in audit_text:
            errors.append(f"{rel}/AUDIT.md: must cite pinned_commit '{pinned}'")
        verdict = (source.get("audit") or {}).get("verdict", "")
        if verdict and verdict not in audit_text:
            errors.append(f"{rel}/AUDIT.md: must record verdict '{verdict}'")

    if kind == "skill":
        if mode not in {"vendored", "metadata_only"}:
            errors.append(f"{rel}/SOURCE.json: skill distribution_mode must be 'vendored' or 'metadata_only'")
        if mode == "vendored":
            if license_spdx not in PERMISSIVE_LICENSES:
                errors.append(
                    f"{rel}/SOURCE.json: vendored skill license '{license_spdx}' is not in permissive allowlist {sorted(PERMISSIVE_LICENSES)}"
                )
            if not (entry_dir / "SKILL.md").is_file():
                errors.append(f"{rel}: vendored skill missing SKILL.md")
            if not (entry_dir / "LICENSE").is_file():
                errors.append(f"{rel}: vendored skill missing upstream LICENSE file")

            declared_hashes = source.get("file_sha256")
            if not isinstance(declared_hashes, dict) or not declared_hashes:
                errors.append(f"{rel}/SOURCE.json: vendored skill requires non-empty 'file_sha256' map")
            else:
                actual_files: dict[str, str] = {}
                for fpath in sorted(entry_dir.rglob("*")):
                    if fpath.is_dir():
                        continue
                    frel = fpath.relative_to(entry_dir).as_posix()
                    if frel in {"SOURCE.json", "AUDIT.md"}:
                        continue
                    actual_files[frel] = sha256_file(fpath)

                missing = set(declared_hashes) - set(actual_files)
                extra = set(actual_files) - set(declared_hashes)
                if missing:
                    errors.append(f"{rel}: files declared in file_sha256 missing on disk: {sorted(missing)}")
                if extra:
                    errors.append(f"{rel}: unhashed files found in vendored skill: {sorted(extra)}")
                for frel, expected in declared_hashes.items():
                    if frel in actual_files and actual_files[frel] != expected:
                        errors.append(
                            f"{rel}: SHA-256 mismatch for {frel} (expected {expected[:12]}, got {actual_files[frel][:12]})"
                        )

    elif kind == "mcp":
        if mode not in {"config_package", "metadata_only"}:
            errors.append(f"{rel}/SOURCE.json: mcp distribution_mode must be 'config_package' or 'metadata_only'")
        if mode == "config_package":
            mcp_json_path = entry_dir / "mcp.json"
            readme_path = entry_dir / "README.md"
            if not mcp_json_path.is_file():
                errors.append(f"{rel}: MCP config_package missing mcp.json")
            else:
                mcp_cfg = _load_json(mcp_json_path, errors)
                if mcp_cfg is not None:
                    servers = mcp_cfg.get("mcpServers")
                    if not isinstance(servers, dict) or not servers:
                        errors.append(f"{rel}/mcp.json: must contain non-empty 'mcpServers' object")
            if not readme_path.is_file() or len(readme_path.read_text(encoding="utf-8").strip()) < 40:
                errors.append(f"{rel}: MCP config_package missing substantive README.md")

            for fpath in entry_dir.rglob("*"):
                if fpath.is_dir():
                    errors.append(f"{rel}: MCP config_package must not contain subdirectories ({fpath.name})")
                elif fpath.name not in MCP_ALLOWED_FILES:
                    errors.append(
                        f"{rel}: unexpected file '{fpath.name}' in MCP config_package (allowed: {sorted(MCP_ALLOWED_FILES)})"
                    )

    # Static security gate on every entry (exclude AUDIT.md prose so documented threat examples don't false-positive)
    report = scan_directory(entry_dir, exclude_names={"AUDIT.md"})
    if report["risk_summary"]["critical"] > 0:
        for f in report["findings"]:
            if f["severity"] == "critical":
                errors.append(
                    f"{rel}/{f['path']}:{f['line']}: CRITICAL static finding [{f['rule_id']}] {f['message']}"
                )

    return {
        "id": source.get("id", slug),
        "name": source.get("name", slug),
        "kind": kind,
        "path": rel,
        "summary": source.get("summary", ""),
        "tags": source.get("tags", []),
        "upstream_url": source.get("upstream_url", ""),
        "upstream_repo": source.get("upstream_repo"),
        "upstream_path": source.get("upstream_path", "."),
        "pinned_commit": pinned,
        "license_spdx": license_spdx,
        "distribution_mode": mode,
        "rating_signals": source.get("rating_signals", {}),
        "audit": source.get("audit", {}),
    }


def _render_markdown_table(entries: list[dict], kind: str) -> str:
    if not entries:
        label = "skills" if kind == "skill" else "MCP servers"
        return f"_No {label} published yet. First daily curation PR is pending review._"

    lines = [
        "| Name | Summary | License | Stars | Audit | Path |",
        "| --- | --- | --- | ---: | --- | --- |",
    ]
    for e in entries:
        stars = (e.get("rating_signals") or {}).get("github_stars")
        stars_str = f"{stars:,}" if isinstance(stars, int) else "—"
        audit = e.get("audit") or {}
        audit_str = f"`{audit.get('verdict', 'PASS')}` ({audit.get('date', '')})"
        summary = str(e.get("summary", "")).replace("|", "\\|").replace("\n", " ")
        name = str(e.get("name", e["id"])).replace("|", "\\|")
        path = e["path"]
        lines.append(
            f"| [{name}]({path}) | {summary} | `{e.get('license_spdx', 'unknown')}` | {stars_str} | {audit_str} | `{path}` |"
        )
    return "\n".join(lines)


def _replace_marker_block(text: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    new_block = f"{start}\n{replacement}\n{end}"
    if not pattern.search(text):
        raise ValueError(f"Missing marker pair {start} .. {end} in README.md")
    return pattern.sub(lambda _: new_block, text, count=1)


def validate_repository(repo_root: Path = REPO_ROOT, sync_index: bool = False) -> tuple[list[str], dict]:
    global REPO_ROOT
    prev_root = REPO_ROOT
    REPO_ROOT = repo_root.resolve()
    errors: list[str] = []

    try:
        rejected_path = REPO_ROOT / "catalog" / "rejected.json"
        if rejected_path.is_file():
            rej = _load_json(rejected_path, errors)
            if rej is not None and not isinstance(rej.get("entries"), list):
                errors.append("catalog/rejected.json: 'entries' must be a list")
        else:
            errors.append("catalog/rejected.json: missing file")

        skills: list[dict] = []
        mcps: list[dict] = []

        for folder_name, kind, bucket in (("skills", "skill", skills), ("mcps", "mcp", mcps)):
            parent = REPO_ROOT / folder_name
            if not parent.is_dir():
                errors.append(f"Missing required top-level directory '{folder_name}/'")
                continue
            for child in sorted(parent.iterdir()):
                if not child.is_dir() or child.name.startswith("."):
                    continue
                entry = _validate_entry(child, kind, errors)
                if entry is not None:
                    bucket.append(entry)

        def sort_key(item: dict) -> tuple[int, str]:
            stars = (item.get("rating_signals") or {}).get("github_stars")
            return (-(stars if isinstance(stars, int) else 0), item["id"])

        skills.sort(key=sort_key)
        mcps.sort(key=sort_key)

        index_data = {
            "schema_version": 1,
            "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "counts": {
                "skills": len(skills),
                "mcps": len(mcps),
                "total": len(skills) + len(mcps),
            },
            "skills": skills,
            "mcps": mcps,
        }

        index_path = REPO_ROOT / "catalog" / "index.json"
        readme_path = REPO_ROOT / "README.md"

        if sync_index:
            index_path.parent.mkdir(parents=True, exist_ok=True)
            index_path.write_text(
                json.dumps(index_data, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            if readme_path.is_file():
                readme = readme_path.read_text(encoding="utf-8")
                readme = _replace_marker_block(
                    readme, SKILLS_START, SKILLS_END, _render_markdown_table(skills, "skill")
                )
                readme = _replace_marker_block(
                    readme, MCPS_START, MCPS_END, _render_markdown_table(mcps, "mcp")
                )
                readme_path.write_text(readme, encoding="utf-8")
        else:
            if not index_path.is_file():
                errors.append("catalog/index.json: missing file (run with --sync-index)")
            else:
                existing = _load_json(index_path, errors)
                if existing is not None:
                    if existing.get("skills") != skills or existing.get("mcps") != mcps:
                        errors.append(
                            "catalog/index.json is out of sync with skills/ and mcps/ (run --sync-index)"
                        )
    finally:
        REPO_ROOT = prev_root

    return errors, index_data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate IteraCompute/agent-skills-mcp repository.")
    parser.add_argument(
        "--sync-index",
        action="store_true",
        help="Regenerate catalog/index.json and README.md catalog tables",
    )
    parser.add_argument("--repo-root", default=str(REPO_ROOT), help="Repository root path")
    args = parser.parse_args(argv)

    errors, index_data = validate_repository(Path(args.repo_root), sync_index=args.sync_index)
    counts = index_data["counts"]
    print(
        f"Validated skills={counts['skills']}, mcps={counts['mcps']}, "
        f"total={counts['total']} | errors={len(errors)}"
    )
    for err in errors:
        print(f"  ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
