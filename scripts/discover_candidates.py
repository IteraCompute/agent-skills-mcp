#!/usr/bin/env python3
"""Discover high-rated, actively maintained AI Agent Skills & MCP Server candidates.

Uses authenticated `gh api` (GitHub REST API) and optionally checks official MCP
Registry (`registry.modelcontextprotocol.io`). Deduplicates against
`catalog/index.json` and `catalog/rejected.json`, and surfaces taxonomy coverage
gaps from `catalog/categories.json` so daily curation builds diverse fine-grained
domains (including video, design, docs, data, devops, coding, security, etc.).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from security_preflight import PERMISSIVE_LICENSES

REPO_ROOT = Path(__file__).resolve().parent.parent

# Dedicated, high-signal Skill collections spanning engineering, media, docs, UI, and AI/ML.
FLAGSHIP_SKILL_REPOS = [
    "anthropics/skills",
    "vercel-labs/agent-skills",
    "obra/superpowers",
    "huggingface/skills",
    "expo/skills",
    "stripe/ai",
    "remotion-dev/skills",
    "supabase/agent-skills",
]

# Dedicated, high-signal official & widely-adopted MCP Server repositories across diverse domains.
FLAGSHIP_MCP_REPOS = [
    "modelcontextprotocol/servers",
    "upstash/context7",
    "microsoft/playwright-mcp",
    "github/github-mcp-server",
    "firecrawl/firecrawl-mcp-server",
    "cloudflare/mcp-server-cloudflare",
    "supabase-community/supabase-mcp",
    "tavily-ai/tavily-mcp",
    "oraios/serena",
    "blender-mcp/blender-mcp",
    "ahujasid/blender-mcp",
    "GLips/Figma-Context-MCP",
    "motherduckdb/mcp-server-motherduck",
]

# Skip meta-lists/aggregators when discovering runnable MCP servers.
AWESOME_PREFIX_SKIP = ("awesome-", "best-mcp", "mcp-list", "curated-")


def gh_api_json(endpoint: str) -> dict | list | None:
    proc = subprocess.run(
        ["gh", "api", endpoint],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None


def check_mcp_registry(query: str) -> list[dict]:
    url = (
        "https://registry.modelcontextprotocol.io/v0/servers?"
        + urllib.parse.urlencode({"search": query, "limit": 5})
    )
    req = urllib.request.Request(url, headers={"User-Agent": "IteraCompute-Curator/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("servers", []) if isinstance(data, dict) else []
    except Exception:
        return []


def load_known_sets(repo_root: Path) -> tuple[set[str], set[str]]:
    indexed: set[str] = set()
    rejected: set[str] = set()

    idx_path = repo_root / "catalog" / "index.json"
    if idx_path.is_file():
        data = json.loads(idx_path.read_text(encoding="utf-8"))
        for bucket in ("skills", "mcps"):
            for item in data.get(bucket, []):
                repo = (item.get("upstream_repo") or "").lower()
                upath = (item.get("upstream_path") or ".").strip("/").lower()
                if repo:
                    indexed.add(f"{repo}::{upath}")
                    if upath in {"", "."}:
                        indexed.add(repo)
                url = (item.get("upstream_url") or "").rstrip("/").lower()
                if url:
                    indexed.add(url)

    rej_path = repo_root / "catalog" / "rejected.json"
    if rej_path.is_file():
        data = json.loads(rej_path.read_text(encoding="utf-8"))
        for item in data.get("entries", []):
            repo = (item.get("upstream_repo") or "").lower()
            upath = (item.get("upstream_path") or ".").strip("/").lower()
            if repo:
                rejected.add(f"{repo}::{upath}")
                if upath in {"", "."}:
                    rejected.add(repo)
            url = (item.get("upstream_url") or "").rstrip("/").lower()
            if url:
                rejected.add(url)

    return indexed, rejected


def load_taxonomy_summary(repo_root: Path) -> dict:
    cat_path = repo_root / "catalog" / "categories.json"
    idx_path = repo_root / "catalog" / "index.json"
    registered: list[str] = []
    if cat_path.is_file():
        data = json.loads(cat_path.read_text(encoding="utf-8"))
        registered = [c["id"] for c in data.get("categories", []) if isinstance(c, dict) and c.get("id")]

    skill_counts: dict[str, int] = {cid: 0 for cid in registered}
    mcp_counts: dict[str, int] = {cid: 0 for cid in registered}
    if idx_path.is_file():
        idx = json.loads(idx_path.read_text(encoding="utf-8"))
        for s in idx.get("skills", []):
            cid = s.get("category")
            if cid:
                skill_counts[cid] = skill_counts.get(cid, 0) + 1
        for m in idx.get("mcps", []):
            cid = m.get("category")
            if cid:
                mcp_counts[cid] = mcp_counts.get(cid, 0) + 1

    return {
        "registered_categories": registered,
        "empty_skill_categories": [cid for cid, n in skill_counts.items() if n == 0],
        "empty_mcp_categories": [cid for cid, n in mcp_counts.items() if n == 0],
    }


def is_known(repo: str, upstream_path: str, url: str, known: set[str]) -> bool:
    r = repo.lower()
    p = upstream_path.strip("/").lower() or "."
    u = url.rstrip("/").lower()
    return f"{r}::{p}" in known or u in known or (p == "." and r in known)


def is_dedicated_mcp_repo(repo: dict) -> bool:
    """Filter out giant general platforms that only tag `mcp-server` as a side feature."""
    name = (repo.get("name") or "").lower()
    desc = (repo.get("description") or "").lower()
    if any(name.startswith(p) for p in AWESOME_PREFIX_SKIP):
        return False
    if "mcp" in name:
        return True
    if any(phrase in desc for phrase in ("mcp server", "model context protocol server", "mcp-server")):
        return True
    return False


def list_skill_paths_in_repo(full_name: str, default_branch: str, *, allow_hidden: bool) -> list[str]:
    tree = gh_api_json(f"repos/{full_name}/git/trees/{default_branch}?recursive=1")
    if not isinstance(tree, dict):
        return []
    paths: list[str] = []
    for node in tree.get("tree", []):
        p = node.get("path", "")
        if node.get("type") != "blob":
            continue
        if p == "SKILL.md" or p.endswith("/SKILL.md"):
            if not allow_hidden and any(seg.startswith(".") for seg in p.split("/")[:-1]):
                continue
            parent = str(Path(p).parent).replace("\\", "/")
            paths.append("." if parent == "." else parent)
    return sorted(set(paths))


def _fetch_repos_parallel(repo_names: list[str]) -> list[dict]:
    results: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(gh_api_json, f"repos/{name}") for name in repo_names]
        for fut in concurrent.futures.as_completed(futures):
            meta = fut.result()
            if isinstance(meta, dict) and meta.get("full_name") and not meta.get("archived"):
                results.append(meta)
    return results


def discover_skills(
    *,
    indexed: set[str],
    rejected: set[str],
    min_stars: int,
    pushed_after: str,
    limit: int,
    max_per_repo: int = 2,
) -> list[dict]:
    seen_repos: dict[str, tuple[str, dict]] = {}

    for meta in _fetch_repos_parallel(FLAGSHIP_SKILL_REPOS):
        seen_repos[meta["full_name"].lower()] = ("flagship", meta)

    queries = [
        f"topic:agent-skills stars:>={min_stars} pushed:>={pushed_after} fork:false archived:false",
        f"topic:claude-skills stars:>={min_stars} pushed:>={pushed_after} fork:false archived:false",
        f"video OR design OR pdf OR ffmpeg topic:agent-skills stars:>=50 pushed:>={pushed_after} fork:false archived:false",
    ]
    for q in queries:
        encoded = urllib.parse.quote(q, safe="")
        res = gh_api_json(f"search/repositories?q={encoded}&sort=stars&order=desc&per_page=15")
        if isinstance(res, dict):
            for item in res.get("items", []):
                fn = item.get("full_name", "")
                name = (item.get("name") or "").lower()
                if fn and not any(name.startswith(p) for p in AWESOME_PREFIX_SKIP):
                    seen_repos.setdefault(fn.lower(), ("github_search", item))

    candidates: list[dict] = []
    sorted_items = sorted(
        seen_repos.values(),
        key=lambda pair: (
            0 if pair[0] == "flagship" else 1,
            -int(pair[1].get("stargazers_count", 0)),
        ),
    )

    for tier, repo in sorted_items:
        full_name = repo["full_name"]
        stars = int(repo.get("stargazers_count", 0))
        spdx = (repo.get("license") or {}).get("spdx_id") or "NOASSERTION"
        default_branch = repo.get("default_branch") or "main"
        html_url = repo.get("html_url") or f"https://github.com/{full_name}"
        pushed_at = repo.get("pushed_at") or ""
        size_kb = int(repo.get("size", 0))
        is_skill_repo = tier == "flagship" or "skill" in (repo.get("name") or "").lower()

        skill_paths = list_skill_paths_in_repo(
            full_name, default_branch, allow_hidden=is_skill_repo
        )
        if not skill_paths:
            continue

        added_from_repo = 0
        for spath in skill_paths:
            entry_url = (
                html_url if spath == "." else f"{html_url}/tree/{default_branch}/{spath}"
            )
            if is_known(full_name, spath, entry_url, indexed) or is_known(
                full_name, spath, entry_url, rejected
            ):
                continue
            candidates.append(
                {
                    "kind": "skill",
                    "source_tier": tier,
                    "upstream_repo": full_name,
                    "upstream_path": spath,
                    "upstream_url": entry_url,
                    "default_branch": default_branch,
                    "stars": stars,
                    "size_kb": size_kb,
                    "pushed_at": pushed_at,
                    "license_spdx": spdx,
                    "permissive_license": spdx in PERMISSIVE_LICENSES,
                    "description": (repo.get("description") or "")[:200],
                    "topics": repo.get("topics") or [],
                }
            )
            added_from_repo += 1
            if added_from_repo >= max_per_repo or len(candidates) >= limit * 2:
                break
        if len(candidates) >= limit * 2:
            break

    candidates.sort(
        key=lambda c: (
            0 if c["source_tier"] == "flagship" else 1,
            not c["permissive_license"],
            -c["stars"],
            c["upstream_repo"],
        )
    )
    return candidates[:limit]


def discover_mcps(
    *,
    indexed: set[str],
    rejected: set[str],
    min_stars: int,
    pushed_after: str,
    limit: int,
) -> list[dict]:
    seen_repos: dict[str, tuple[str, dict]] = {}

    for meta in _fetch_repos_parallel(FLAGSHIP_MCP_REPOS):
        seen_repos[meta["full_name"].lower()] = ("flagship", meta)

    queries = [
        f"topic:mcp-server stars:>={min_stars} pushed:>={pushed_after} fork:false archived:false",
        f"topic:model-context-protocol stars:>={min_stars} pushed:>={pushed_after} fork:false archived:false",
        f"video OR figma OR audio OR database OR blender topic:mcp-server stars:>=200 pushed:>={pushed_after} fork:false archived:false",
    ]
    for q in queries:
        encoded = urllib.parse.quote(q, safe="")
        res = gh_api_json(f"search/repositories?q={encoded}&sort=stars&order=desc&per_page=20")
        if isinstance(res, dict):
            for item in res.get("items", []):
                fn = item.get("full_name", "")
                if fn and is_dedicated_mcp_repo(item):
                    seen_repos.setdefault(fn.lower(), ("github_search", item))

    candidates: list[dict] = []
    sorted_items = sorted(
        seen_repos.values(),
        key=lambda pair: (
            0 if pair[0] == "flagship" else 1,
            -int(pair[1].get("stargazers_count", 0)),
        ),
    )

    for tier, repo in sorted_items:
        full_name = repo["full_name"]
        html_url = repo.get("html_url") or f"https://github.com/{full_name}"
        if is_known(full_name, ".", html_url, indexed) or is_known(
            full_name, ".", html_url, rejected
        ):
            continue
        spdx = (repo.get("license") or {}).get("spdx_id") or "NOASSERTION"
        candidates.append(
            {
                "kind": "mcp",
                "source_tier": tier,
                "upstream_repo": full_name,
                "upstream_path": ".",
                "upstream_url": html_url,
                "default_branch": repo.get("default_branch") or "main",
                "stars": int(repo.get("stargazers_count", 0)),
                "size_kb": int(repo.get("size", 0)),
                "pushed_at": repo.get("pushed_at") or "",
                "license_spdx": spdx,
                "permissive_license": spdx in PERMISSIVE_LICENSES,
                "language": repo.get("language") or "",
                "description": (repo.get("description") or "")[:200],
                "topics": repo.get("topics") or [],
            }
        )
        if len(candidates) >= limit:
            break

    return candidates


def list_community_recommendation_issues(repo_slug: str) -> list[dict]:
    res = gh_api_json(f"repos/{repo_slug}/issues?state=open&labels=community-submission&per_page=20")
    if not isinstance(res, list):
        return []
    out: list[dict] = []
    for item in res:
        if "pull_request" in item:
            continue
        out.append(
            {
                "number": item.get("number"),
                "title": item.get("title"),
                "url": item.get("html_url"),
                "author": (item.get("user") or {}).get("login"),
                "created_at": item.get("created_at"),
            }
        )
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Discover high-rated AI Agent Skills & MCP Server candidates."
    )
    parser.add_argument("--limit", type=int, default=10, help="Max candidates per category")
    parser.add_argument("--max-per-repo", type=int, default=2, help="Max skill candidates per repo")
    parser.add_argument("--skill-min-stars", type=int, default=100)
    parser.add_argument("--mcp-min-stars", type=int, default=500)
    parser.add_argument("--active-days", type=int, default=240)
    parser.add_argument("--repo-slug", default="IteraCompute/agent-skills-mcp")
    parser.add_argument("--check-registry-query", default="", help="Optional live MCP Registry search term")
    parser.add_argument("--out", default="", help="Optional JSON output file path")
    args = parser.parse_args(argv)

    pushed_after = (
        dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.active_days)
    ).strftime("%Y-%m-%d")

    indexed, rejected = load_known_sets(REPO_ROOT)

    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "filters": {
            "skill_min_stars": args.skill_min_stars,
            "mcp_min_stars": args.mcp_min_stars,
            "pushed_after": pushed_after,
        },
        "taxonomy": load_taxonomy_summary(REPO_ROOT),
        "community_recommendation_issues": list_community_recommendation_issues(args.repo_slug),
        "skills": discover_skills(
            indexed=indexed,
            rejected=rejected,
            min_stars=args.skill_min_stars,
            pushed_after=pushed_after,
            limit=args.limit,
            max_per_repo=args.max_per_repo,
        ),
        "mcps": discover_mcps(
            indexed=indexed,
            rejected=rejected,
            min_stars=args.mcp_min_stars,
            pushed_after=pushed_after,
            limit=args.limit,
        ),
    }
    if args.check_registry_query:
        payload["official_mcp_registry_hits"] = check_mcp_registry(args.check_registry_query)

    text = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
