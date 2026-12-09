#!/usr/bin/env python3
"""Zero-dependency CLI for searching, verifying, installing, and contributing
entries in IteraCompute/agent-skills-mcp.

Examples:
  python -X utf8 scripts/hub.py search mermaid
  python -X utf8 scripts/hub.py bundles
  python -X utf8 scripts/hub.py install-skill planning-with-files --client claude
  python -X utf8 scripts/hub.py install-bundle fullstack-engineer --client cursor
  python -X utf8 scripts/hub.py install-profile profiles/team-allowlist.example.json --client claude
  python -X utf8 scripts/hub.py print-mcp rust-blender-mcp mcp-mermaid
  python -X utf8 scripts/hub.py new-entry --kind skill --slug my-skill --category architecture-planning
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

from security_preflight import sha256_file

REPO_ROOT = Path(__file__).resolve().parent.parent
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")

CLIENT_SKILL_DIRS: dict[str, Path] = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".codex" / "skills",
    "antigravity": Path.home() / ".agents" / "skills",
    "cursor": Path.cwd() / ".cursor" / "skills",
    "windsurf": Path.cwd() / ".windsurf" / "skills",
}


def _load_index(repo_root: Path = REPO_ROOT) -> dict:
    return json.loads((repo_root / "catalog" / "index.json").read_text(encoding="utf-8"))


def _load_bundles(repo_root: Path = REPO_ROOT) -> list[dict]:
    path = repo_root / "catalog" / "bundles.json"
    if not path.is_file():
        return []
    return json.loads(path.read_text(encoding="utf-8")).get("bundles", [])


def _verify_skill_hashes(skill_dir: Path) -> tuple[dict, list[str]]:
    source = json.loads((skill_dir / "SOURCE.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    if source.get("distribution_mode") != "vendored":
        errors.append(
            f"{skill_dir.name} is '{source.get('distribution_mode')}' (not vendored); "
            f"install directly from upstream: {source.get('upstream_url')}"
        )
        return source, errors

    declared = source.get("file_sha256") or {}
    for rel, expected in declared.items():
        target = skill_dir / rel
        if not target.is_file():
            errors.append(f"Missing vendored file: {rel}")
            continue
        actual = sha256_file(target)
        if actual != expected:
            errors.append(f"SHA-256 mismatch for {rel}: expected {expected[:12]}, got {actual[:12]}")
    return source, errors


def install_skill(
    slug: str,
    dest_root: Path,
    *,
    repo_root: Path = REPO_ROOT,
    force: bool = False,
) -> Path:
    if not SLUG_RE.match(slug):
        raise ValueError(f"Invalid skill slug: {slug!r}")
    skill_dir = repo_root / "skills" / slug
    if not skill_dir.is_dir():
        raise FileNotFoundError(f"Skill not found in catalog: skills/{slug}")

    source, errors = _verify_skill_hashes(skill_dir)
    if errors:
        raise RuntimeError("Integrity check failed:\n  - " + "\n  - ".join(errors))

    target_dir = dest_root / slug
    if target_dir.exists():
        if not force:
            raise FileExistsError(f"Destination already exists: {target_dir} (pass --force to overwrite)")
        shutil.rmtree(target_dir)

    target_dir.mkdir(parents=True, exist_ok=True)
    for rel in sorted((source.get("file_sha256") or {}).keys()):
        src_file = skill_dir / rel
        dst_file = target_dir / rel
        dst_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_file, dst_file)
    # Include AUDIT.md & SOURCE.json for local audit traceability
    for meta in ("AUDIT.md", "SOURCE.json"):
        mp = skill_dir / meta
        if mp.is_file():
            shutil.copy2(mp, target_dir / meta)
    return target_dir


def merge_mcp_configs(slugs: list[str], *, repo_root: Path = REPO_ROOT) -> dict:
    merged: dict[str, dict] = {}
    for slug in slugs:
        if not SLUG_RE.match(slug):
            raise ValueError(f"Invalid MCP slug: {slug!r}")
        cfg_path = repo_root / "mcps" / slug / "mcp.json"
        if not cfg_path.is_file():
            raise FileNotFoundError(f"MCP config not found: mcps/{slug}/mcp.json")
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        for server_name, server_spec in (cfg.get("mcpServers") or {}).items():
            merged[server_name] = server_spec
    return {"mcpServers": merged}


def search_entries(
    query: str,
    *,
    kind: str = "all",
    category: str = "",
    limit: int = 20,
    repo_root: Path = REPO_ROOT,
) -> list[dict]:
    idx = _load_index(repo_root)
    q = query.strip().lower()
    buckets = ("skills", "mcps") if kind == "all" else ("skills",) if kind == "skill" else ("mcps",)
    hits: list[dict] = []
    for bucket in buckets:
        for item in idx.get(bucket, []):
            if category and item.get("category") != category:
                continue
            hay_parts = [
                item.get("id", ""),
                item.get("name", ""),
                item.get("summary", ""),
                item.get("category", ""),
                " ".join(item.get("tags") or []),
            ]
            for loc_map in (item.get("i18n") or {}).values():
                if isinstance(loc_map, dict):
                    hay_parts.append(loc_map.get("name", ""))
                    hay_parts.append(loc_map.get("summary", ""))
            hay = " ".join(hay_parts).lower()
            if not q or all(tok in hay for tok in q.split()):
                hits.append(item)
    hits.sort(
        key=lambda e: (
            -((e.get("rating_signals") or {}).get("github_stars") or 0),
            e.get("id", ""),
        )
    )
    return hits[:limit]


def _resolve_dest(client: str, dest: str) -> Path:
    if dest:
        return Path(dest).expanduser().resolve()
    if client not in CLIENT_SKILL_DIRS:
        raise ValueError(f"Unknown client '{client}'. Choose from {sorted(CLIENT_SKILL_DIRS)} or pass --dest.")
    return CLIENT_SKILL_DIRS[client]


def cmd_search(args: argparse.Namespace) -> int:
    hits = search_entries(
        args.query, kind=args.kind, category=args.category, limit=args.limit, repo_root=REPO_ROOT
    )
    if not hits:
        print("No matching audited entries found.")
        return 0
    for e in hits:
        stars = (e.get("rating_signals") or {}).get("github_stars")
        stars_s = f"{stars:,}" if isinstance(stars, int) else "-"
        verdict = (e.get("audit") or {}).get("verdict", "PASS")
        print(
            f"[{e['kind']:5s}] {e['id']:32s} | {e['category']:30s} | *{stars_s:>8s} | {verdict:15s} | {e['summary'][:90]}"
        )
    return 0


def cmd_bundles(_args: argparse.Namespace) -> int:
    for b in _load_bundles():
        print(f"{b['icon']} {b['id']} — {b['names']['en']} / {b['names']['zh-CN']}")
        print(f"   Skills ({len(b['skills'])}): {', '.join(b['skills'])}")
        print(f"   MCPs   ({len(b['mcps'])}): {', '.join(b['mcps'])}")
    return 0


def cmd_install_skill(args: argparse.Namespace) -> int:
    dest_root = _resolve_dest(args.client, args.dest)
    for slug in args.slugs:
        out = install_skill(slug, dest_root, force=args.force)
        print(f"OK [SHA-256 verified] installed skills/{slug} -> {out}")
    return 0


def _install_collection(skills: list[str], mcps: list[str], dest_root: Path, force: bool) -> None:
    for slug in skills:
        out = install_skill(slug, dest_root, force=force)
        print(f"OK [SHA-256 verified] installed skills/{slug} -> {out}")
    if mcps:
        print("\nPinned MCP configuration (merge into your client's mcpServers):")
        print(json.dumps(merge_mcp_configs(mcps), indent=2, ensure_ascii=False))


def cmd_install_bundle(args: argparse.Namespace) -> int:
    bundles = {b["id"]: b for b in _load_bundles()}
    if args.bundle not in bundles:
        print(f"Unknown bundle '{args.bundle}'. Available: {', '.join(sorted(bundles))}", file=sys.stderr)
        return 1
    b = bundles[args.bundle]
    _install_collection(b["skills"], b["mcps"], _resolve_dest(args.client, args.dest), args.force)
    return 0


def cmd_install_profile(args: argparse.Namespace) -> int:
    profile = json.loads(Path(args.profile).read_text(encoding="utf-8"))
    _install_collection(
        profile.get("skills") or [],
        profile.get("mcps") or [],
        _resolve_dest(args.client, args.dest),
        args.force,
    )
    return 0


def cmd_print_mcp(args: argparse.Namespace) -> int:
    print(json.dumps(merge_mcp_configs(args.slugs), indent=2, ensure_ascii=False))
    return 0


def cmd_new_entry(args: argparse.Namespace) -> int:
    if not SLUG_RE.match(args.slug):
        print(f"Invalid slug '{args.slug}': use lowercase letters, digits, hyphens.", file=sys.stderr)
        return 1
    folder = REPO_ROOT / ("skills" if args.kind == "skill" else "mcps") / args.slug
    if folder.exists():
        print(f"Entry already exists: {folder}", file=sys.stderr)
        return 1
    today = dt.date.today().isoformat()
    folder.mkdir(parents=True)
    source = {
        "id": args.slug,
        "name": args.slug.replace("-", " ").title(),
        "kind": args.kind,
        "category": args.category,
        "summary": "Concise English summary (<= 220 chars).",
        "i18n": {
            "zh-CN": {"name": "中文名称", "summary": "简明中文简介。"},
            "ja": {"name": "日本語名", "summary": "簡潔な日本語概要。"},
            "ko": {"name": "한국어 이름", "summary": "간결한 한국어 요약."},
        },
        "tags": [args.category],
        "upstream_url": "https://github.com/OWNER/REPO",
        "upstream_repo": "OWNER/REPO",
        "upstream_path": ".",
        "pinned_commit": "0" * 40,
        "license_spdx": "MIT",
        "distribution_mode": "vendored" if args.kind == "skill" else "config_package",
        "rating_signals": {"github_stars": 0, "fetched_at": today},
        "audit": {
            "date": today,
            "auditor": "Community Contributor (Pending Maintainer Audit)",
            "verdict": "PASS",
            "preflight_critical": 0,
            "preflight_high": 0,
            "notes": "Describe files inspected, permissions, and any caveats.",
        },
    }
    if args.kind == "skill":
        source["file_sha256"] = {}
        (folder / "SKILL.md").write_text(
            f"---\nname: {args.slug}\ndescription: Describe what this skill does.\n---\n\n# {source['name']}\n",
            encoding="utf-8",
        )
    else:
        (folder / "mcp.json").write_text(
            json.dumps(
                {
                    "mcpServers": {
                        args.slug: {
                            "command": "npx",
                            "args": ["-y", "PACKAGE_NAME@EXACT_VERSION"],
                        }
                    }
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        (folder / "README.md").write_text(
            f"# {source['name']} Setup\n\nDocument prerequisites, pinned version install, environment placeholders, and tools.\n",
            encoding="utf-8",
        )
    (folder / "SOURCE.json").write_text(json.dumps(source, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (folder / "AUDIT.md").write_text(
        f"# Security & Quality Audit — {source['name']}\n\n"
        f"- **Pinned Commit**: `{'0' * 40}`\n"
        f"- **Verdict**: `PASS`\n\n"
        f"## Review Notes\n\nReplace with static preflight results and line-by-line inspection findings.\n",
        encoding="utf-8",
    )
    print(f"Scaffolded {folder.relative_to(REPO_ROOT).as_posix()}/")
    print("Next steps:")
    print("  1. Populate upstream files/config, pinned commit, and AUDIT.md")
    print(f"  2. Run: python -X utf8 scripts/security_preflight.py {folder.relative_to(REPO_ROOT).as_posix()}")
    print("  3. Run: python -X utf8 scripts/validate_repo.py --sync-index && python -X utf8 scripts/validate_repo.py")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="IteraCompute Agent Skills & MCP Hub CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search audited Skills & MCPs across all 4 locales")
    p_search.add_argument("query", nargs="?", default="")
    p_search.add_argument("--kind", choices=["all", "skill", "mcp"], default="all")
    p_search.add_argument("--category", default="")
    p_search.add_argument("--limit", type=int, default=20)
    p_search.set_defaults(func=cmd_search)

    p_bundles = sub.add_parser("bundles", help="List curated role-based Starter Packs")
    p_bundles.set_defaults(func=cmd_bundles)

    p_is = sub.add_parser("install-skill", help="Verify SHA-256 and install one or more vendored Skills")
    p_is.add_argument("slugs", nargs="+")
    p_is.add_argument("--client", default="claude", choices=sorted(CLIENT_SKILL_DIRS))
    p_is.add_argument("--dest", default="", help="Custom destination skills directory")
    p_is.add_argument("--force", action="store_true", help="Overwrite existing installed skill")
    p_is.set_defaults(func=cmd_install_skill)

    p_ib = sub.add_parser("install-bundle", help="Install a curated Starter Pack (Skills + pinned MCP config)")
    p_ib.add_argument("bundle")
    p_ib.add_argument("--client", default="claude", choices=sorted(CLIENT_SKILL_DIRS))
    p_ib.add_argument("--dest", default="")
    p_ib.add_argument("--force", action="store_true")
    p_ib.set_defaults(func=cmd_install_bundle)

    p_ip = sub.add_parser("install-profile", help="Install Skills & print MCP config from a forked profile JSON")
    p_ip.add_argument("profile")
    p_ip.add_argument("--client", default="claude", choices=sorted(CLIENT_SKILL_DIRS))
    p_ip.add_argument("--dest", default="")
    p_ip.add_argument("--force", action="store_true")
    p_ip.set_defaults(func=cmd_install_profile)

    p_mcp = sub.add_parser("print-mcp", help="Merge and print pinned mcpServers JSON for one or more MCPs")
    p_mcp.add_argument("slugs", nargs="+")
    p_mcp.set_defaults(func=cmd_print_mcp)

    p_new = sub.add_parser("new-entry", help="Scaffold a new Skill or MCP PR entry")
    p_new.add_argument("--kind", required=True, choices=["skill", "mcp"])
    p_new.add_argument("--slug", required=True)
    p_new.add_argument("--category", required=True)
    p_new.set_defaults(func=cmd_new_entry)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
