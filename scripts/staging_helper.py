#!/usr/bin/env python3
"""Safe staging helper strictly scoped to <repo>/.staging/ for daily audits."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

from security_preflight import sha256_file

REPO_ROOT = Path(__file__).resolve().parent.parent
STAGING_ROOT = REPO_ROOT / ".staging"
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")


def _validate_slug(slug: str) -> str:
    if not SLUG_RE.match(slug):
        raise ValueError(f"Invalid slug '{slug}': must match {SLUG_RE.pattern}")
    return slug


def _on_rm_error(func, path, _exc_info) -> None:
    os.chmod(path, stat.S_IWRITE)
    func(path)


def _safe_rmtree(path: Path) -> None:
    resolved = path.resolve()
    staging_resolved = STAGING_ROOT.resolve()
    if resolved != staging_resolved and staging_resolved not in resolved.parents:
        raise ValueError(f"Refusing to delete path outside .staging: {resolved}")
    if resolved.exists():
        shutil.rmtree(resolved, onerror=_on_rm_error)


def cmd_clone(slug: str, repo_url: str, branch: str = "") -> dict:
    _validate_slug(slug)
    if not repo_url.startswith("https://"):
        raise ValueError("repo_url must use https://")
    STAGING_ROOT.mkdir(parents=True, exist_ok=True)
    target = STAGING_ROOT / slug
    _safe_rmtree(target)

    cmd = [
        "git",
        "-c",
        "http.lowSpeedLimit=1024",
        "-c",
        "http.lowSpeedTime=30",
        "clone",
        "--depth",
        "1",
    ]
    if branch:
        cmd.extend(["--branch", branch])
    cmd.extend([repo_url, str(target)])
    env = os.environ.copy()
    env["GIT_LFS_SKIP_SMUDGE"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
        env=env,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git clone failed: {proc.stderr.strip()}")

    rev = subprocess.run(
        ["git", "-C", str(target), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return {
        "slug": slug,
        "staged_dir": str(target),
        "pinned_commit": rev.stdout.strip(),
    }


def _find_license_file(staged_repo: Path) -> Path | None:
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"):
        p = staged_repo / name
        if p.is_file():
            return p
    return None


def cmd_copy_skill(slug: str, upstream_path: str, dest_slug: str) -> dict:
    _validate_slug(slug)
    _validate_slug(dest_slug)
    staged_repo = (STAGING_ROOT / slug).resolve()
    if not staged_repo.is_dir():
        raise FileNotFoundError(f"Staged repo not found: {staged_repo}")

    src = (staged_repo / upstream_path).resolve()
    if src != staged_repo and staged_repo not in src.parents:
        raise ValueError(f"upstream_path escapes staged repo: {upstream_path}")
    if not src.is_dir():
        raise FileNotFoundError(f"Skill directory not found in staged repo: {src}")

    dest = (REPO_ROOT / "skills" / dest_slug).resolve()
    if dest.exists():
        shutil.rmtree(dest, onerror=_on_rm_error)

    def ignore_git(_d: str, names: list[str]) -> set[str]:
        return {n for n in names if n in {".git", "__pycache__", ".DS_Store"}}

    shutil.copytree(src, dest, ignore=ignore_git)

    if not (dest / "LICENSE").is_file():
        root_lic = _find_license_file(staged_repo)
        if root_lic is not None:
            shutil.copy2(root_lic, dest / "LICENSE")

    file_hashes: dict[str, str] = {}
    for fpath in sorted(dest.rglob("*")):
        if fpath.is_dir():
            continue
        rel = fpath.relative_to(dest).as_posix()
        if rel in {"SOURCE.json", "AUDIT.md"}:
            continue
        file_hashes[rel] = sha256_file(fpath)

    return {
        "dest_dir": str(dest),
        "file_count": len(file_hashes),
        "file_sha256": file_hashes,
    }


def cmd_clean() -> dict:
    existed = STAGING_ROOT.exists()
    _safe_rmtree(STAGING_ROOT)
    return {"cleaned": existed, "exists_after": STAGING_ROOT.exists()}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage .staging/ safely for Skill & MCP audits.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_clone = sub.add_parser("clone", help="Shallow-clone an upstream repo into .staging/<slug>")
    p_clone.add_argument("slug")
    p_clone.add_argument("repo_url")
    p_clone.add_argument("--branch", default="")

    p_copy = sub.add_parser("copy-skill", help="Copy a vetted skill from .staging/ into skills/<dest_slug>/")
    p_copy.add_argument("slug")
    p_copy.add_argument("upstream_path")
    p_copy.add_argument("dest_slug")

    sub.add_parser("clean", help="Remove all temporary files under .staging/")

    args = parser.parse_args(argv)
    if args.command == "clone":
        out = cmd_clone(args.slug, args.repo_url, branch=args.branch)
    elif args.command == "copy-skill":
        out = cmd_copy_skill(args.slug, args.upstream_path, args.dest_slug)
    else:
        out = cmd_clean()
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
