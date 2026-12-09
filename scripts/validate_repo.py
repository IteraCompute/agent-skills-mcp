#!/usr/bin/env python3
"""Validate repository schema, fine-grained categories, licenses, SHA-256 integrity,
and static security gates.

With `--sync-index`, deterministically regenerates `catalog/index.json` and all
localized README catalog sections (`README.md`, `README.zh-CN.md`, `README.ja.md`,
`README.ko.md`). Without `--sync-index`, fails if any README or index is out of sync.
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
METADATA_ONLY_ALLOWED_FILES = {"README.md", "SOURCE.json", "AUDIT.md"}

FORBIDDEN_GENERIC_CATEGORIES = {
    "other",
    "others",
    "misc",
    "miscellaneous",
    "general",
    "uncategorized",
    "unknown",
    "default",
}

LOCALE_READMES: list[tuple[str, str]] = [
    ("en", "README.md"),
    ("zh-CN", "README.zh-CN.md"),
    ("ja", "README.ja.md"),
    ("ko", "README.ko.md"),
]

STATS_START = "<!-- CATALOG:STATS:START -->"
STATS_END = "<!-- CATALOG:STATS:END -->"
SKILLS_START = "<!-- CATALOG:SKILLS:START -->"
SKILLS_END = "<!-- CATALOG:SKILLS:END -->"
MCPS_START = "<!-- CATALOG:MCPS:START -->"
MCPS_END = "<!-- CATALOG:MCPS:END -->"

RECOMMEND_ISSUE_URL = (
    "https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml"
)

UI_STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "stats": "**Live Catalog**: `{skills}` Audited Skills · `{mcps}` Audited MCP Servers · `{active_cats}` Active Sub-Categories (`{total_cats}` Registered Domains)",
        "nav_title": "**Sub-Categories (click to jump):**",
        "col_name": "Name",
        "col_summary": "Summary",
        "col_license": "License",
        "col_stars": "Stars",
        "col_audit": "Audit",
        "col_path": "Directory",
        "back_skill": "↑ Back to Agent Skills Index",
        "back_mcp": "↑ Back to MCP Servers Index",
        "empty_skill": "_No skills published yet. First daily curation PR is pending review._",
        "empty_mcp": "_No MCP servers published yet. First daily curation PR is pending review._",
        "more_cats_summary": "More registered fine-grained sub-categories ready for curation ({count}) — click to view or recommend",
        "more_cats_hint": "New entries automatically appear under their sub-category once audited. Missing a domain? Add a fine-grained category in `catalog/categories.json` or [recommend one via Issue]({url}).",
    },
    "zh-CN": {
        "stats": "**实时收录统计**：`{skills}` 个已审计 Skills · `{mcps}` 个已审计 MCP Servers · `{active_cats}` 个已启用细分领域（共注册 `{total_cats}` 个细分分类，支持按需自动扩类）",
        "nav_title": "**细分领域导航（点击直达）：**",
        "col_name": "名称",
        "col_summary": "简介",
        "col_license": "开源协议",
        "col_stars": "Stars",
        "col_audit": "安全审计",
        "col_path": "目录",
        "back_skill": "↑ 返回 Agent Skills 分类导航",
        "back_mcp": "↑ 返回 MCP Servers 分类导航",
        "empty_skill": "_暂未发布 Skills，等待最新每日精选 PR 合并。_",
        "empty_mcp": "_暂未发布 MCP Servers，等待最新每日精选 PR 合并。_",
        "more_cats_summary": "更多已注册的细分领域分类（待收录 {count} 个，点击展开 / 欢迎推荐）",
        "more_cats_hint": "新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐]({url})。",
    },
    "ja": {
        "stats": "**収録状況**：監査済み Skills `{skills}` 件 · 監査済み MCP Servers `{mcps}` 件 · 掲載中サブカテゴリ `{active_cats}` 件（登録済み細分類 `{total_cats}` 件・自動拡張対応）",
        "nav_title": "**細分類ナビゲーション（クリックで移動）：**",
        "col_name": "名称",
        "col_summary": "概要",
        "col_license": "ライセンス",
        "col_stars": "Stars",
        "col_audit": "セキュリティ監査",
        "col_path": "ディレクトリ",
        "back_skill": "↑ Agent Skills カテゴリ一覧へ戻る",
        "back_mcp": "↑ MCP Servers カテゴリ一覧へ戻る",
        "empty_skill": "_公開済みの Skills はまだありません。_",
        "empty_mcp": "_公開済みの MCP Servers はまだありません。_",
        "more_cats_summary": "その他の登録済み細分類（未収録 {count} 件 — クリックで表示・推薦）",
        "more_cats_hint": "新規エントリーは監査完了後に該当サブカテゴリへ自動追加されます。該当分類がない場合は `catalog/categories.json` に新しい細分類を作成できます（[Issue で推薦]({url})）。",
    },
    "ko": {
        "stats": "**실시간 수록 현황**: 보안 감사 완료 Skills `{skills}`개 · MCP Servers `{mcps}`개 · 활성 세부 카테고리 `{active_cats}`개 (전체 등록 `{total_cats}`개 · 자동 확장 지원)",
        "nav_title": "**세부 분야 바로가기 (클릭하여 이동):**",
        "col_name": "이름",
        "col_summary": "요약",
        "col_license": "라이선스",
        "col_stars": "Stars",
        "col_audit": "보안 감사",
        "col_path": "경로",
        "back_skill": "↑ Agent Skills 분류 목차로 돌아가기",
        "back_mcp": "↑ MCP Servers 분류 목차로 돌아가기",
        "empty_skill": "_아직 게시된 Skill이 없습니다._",
        "empty_mcp": "_아직 게시된 MCP 서버가 없습니다._",
        "more_cats_summary": "추가 등록된 세부 카테고리 ({count}개 대기 중 — 펼쳐서 보기 및 추천)",
        "more_cats_hint": "새 항목은 보안 감사를 통과하면 해당 세부 카테고리에 자동 반영됩니다. 적합한 분류가 없으면 `catalog/categories.json`에 새 세부 카테고리를 추가하거나 [Issue로 추천]({url})해 주세요.",
    },
}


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


def _load_categories(repo_root: Path, errors: list[str]) -> tuple[list[dict], dict[str, dict]]:
    cat_path = repo_root / "catalog" / "categories.json"
    if not cat_path.is_file():
        errors.append("catalog/categories.json: missing file")
        return [], {}
    data = _load_json(cat_path, errors)
    if data is None:
        return [], {}

    raw_cats = data.get("categories")
    if not isinstance(raw_cats, list) or not raw_cats:
        errors.append("catalog/categories.json: 'categories' must be a non-empty list")
        return [], {}

    required_locales = [loc for loc, _ in LOCALE_READMES]
    cats: list[dict] = []
    by_id: dict[str, dict] = {}
    for idx, cat in enumerate(raw_cats):
        if not isinstance(cat, dict):
            errors.append(f"catalog/categories.json: categories[{idx}] must be an object")
            continue
        cid = cat.get("id")
        if not isinstance(cid, str) or not SLUG_RE.match(cid):
            errors.append(f"catalog/categories.json: invalid category id {cid!r}")
            continue
        if cid in FORBIDDEN_GENERIC_CATEGORIES:
            errors.append(
                f"catalog/categories.json: generic catch-all category '{cid}' is forbidden; create a fine-grained domain slug instead"
            )
            continue
        if cid in by_id:
            errors.append(f"catalog/categories.json: duplicate category id '{cid}'")
            continue

        names = cat.get("names")
        descs = cat.get("descriptions")
        if not isinstance(names, dict):
            errors.append(f"catalog/categories.json: category '{cid}' missing 'names' object")
        else:
            for loc in required_locales:
                if not isinstance(names.get(loc), str) or not names[loc].strip():
                    errors.append(
                        f"catalog/categories.json: category '{cid}' missing localized name for '{loc}'"
                    )
        if not isinstance(descs, dict):
            errors.append(f"catalog/categories.json: category '{cid}' missing 'descriptions' object")
        else:
            for loc in required_locales:
                if not isinstance(descs.get(loc), str) or not descs[loc].strip():
                    errors.append(
                        f"catalog/categories.json: category '{cid}' missing localized description for '{loc}'"
                    )

        icon = str(cat.get("icon") or "•").strip()
        if re.fullmatch(r"[A-Za-z0-9_-]{2,}", icon):
            errors.append(
                f"catalog/categories.json: category '{cid}' has ASCII placeholder icon {icon!r}; use a Unicode emoji"
            )

        norm = {
            "id": cid,
            "icon": icon,
            "order": int(cat.get("order", 999)),
            "names": names if isinstance(names, dict) else {},
            "descriptions": descs if isinstance(descs, dict) else {},
        }
        cats.append(norm)
        by_id[cid] = norm

    cats.sort(key=lambda c: (c["order"], c["id"]))
    return cats, by_id


def _validate_source_common(
    entry_dir: Path,
    kind: str,
    source: dict,
    categories_by_id: dict[str, dict],
    errors: list[str],
) -> None:
    rel = entry_dir.relative_to(REPO_ROOT).as_posix()
    slug = entry_dir.name

    required_str = [
        "id",
        "name",
        "kind",
        "category",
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

    category = source.get("category", "")
    if isinstance(category, str) and category:
        if category in FORBIDDEN_GENERIC_CATEGORIES:
            errors.append(
                f"{rel}/SOURCE.json: generic category '{category}' is forbidden; assign or create a fine-grained category in catalog/categories.json"
            )
        elif categories_by_id and category not in categories_by_id:
            errors.append(
                f"{rel}/SOURCE.json: category '{category}' is not registered in catalog/categories.json"
            )

    summary = source.get("summary", "")
    if isinstance(summary, str) and len(summary) > 220:
        errors.append(f"{rel}/SOURCE.json: 'summary' exceeds 220 chars")

    i18n = source.get("i18n")
    if i18n is not None:
        if not isinstance(i18n, dict):
            errors.append(f"{rel}/SOURCE.json: 'i18n' must be an object keyed by locale")
        else:
            for loc, loc_val in i18n.items():
                if not isinstance(loc_val, dict):
                    errors.append(f"{rel}/SOURCE.json: i18n['{loc}'] must be an object")
                    continue
                for subk in ("name", "summary"):
                    if subk in loc_val and (
                        not isinstance(loc_val[subk], str) or not loc_val[subk].strip()
                    ):
                        errors.append(
                            f"{rel}/SOURCE.json: i18n['{loc}']['{subk}'] must be a non-empty string"
                        )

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


def _validate_entry(
    entry_dir: Path,
    kind: str,
    categories_by_id: dict[str, dict],
    errors: list[str],
) -> dict | None:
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

    _validate_source_common(entry_dir, kind, source, categories_by_id, errors)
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
        elif mode == "metadata_only":
            readme_path = entry_dir / "README.md"
            if not readme_path.is_file() or len(readme_path.read_text(encoding="utf-8").strip()) < 40:
                errors.append(f"{rel}: metadata_only skill missing substantive README.md")
            for fpath in entry_dir.rglob("*"):
                if fpath.is_dir():
                    errors.append(f"{rel}: metadata_only skill must not contain subdirectories ({fpath.name})")
                elif fpath.name not in METADATA_ONLY_ALLOWED_FILES:
                    errors.append(
                        f"{rel}: metadata_only skill must not vendor upstream file '{fpath.name}'"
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

    entry_obj = {
        "id": source.get("id", slug),
        "name": source.get("name", slug),
        "kind": kind,
        "category": source.get("category", ""),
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
    if isinstance(source.get("i18n"), dict):
        entry_obj["i18n"] = source["i18n"]
    return entry_obj


def _localized_entry_field(entry: dict, locale: str, field: str) -> str:
    i18n = entry.get("i18n")
    if isinstance(i18n, dict):
        loc_map = i18n.get(locale)
        if isinstance(loc_map, dict) and isinstance(loc_map.get(field), str) and loc_map[field].strip():
            return loc_map[field].strip()
    return str(entry.get(field, ""))


def _render_stats_line(
    *,
    locale: str,
    skills: list[dict],
    mcps: list[dict],
    categories: list[dict],
    rejected_count: int = 0,
) -> str:
    ui = UI_STRINGS[locale]
    active_cats = {e["category"] for e in skills + mcps if e.get("category")}
    total = len(skills) + len(mcps)
    blocked_badge = (
        f'  <a href="SECURITY_FINDINGS.md"><img src="https://img.shields.io/badge/Blocked_Threats-{rejected_count}-DC2626?style=for-the-badge" alt="Blocked Threats"></a>\n'
        if rejected_count > 0
        else ""
    )
    badges = (
        '<p align="center">\n'
        f'  <a href="#catalog-skills"><img src="https://img.shields.io/badge/Agent_Skills-{len(skills)}-087DFF?style=for-the-badge" alt="Agent Skills"></a>\n'
        f'  <a href="#catalog-mcps"><img src="https://img.shields.io/badge/MCP_Servers-{len(mcps)}-6366F1?style=for-the-badge" alt="MCP Servers"></a>\n'
        f'  <a href="catalog/index.json"><img src="https://img.shields.io/badge/Total_Audited-{total}-10B981?style=for-the-badge" alt="Total Audited"></a>\n'
        f"{blocked_badge}"
        f'  <a href="catalog/categories.json"><img src="https://img.shields.io/badge/Sub--Categories-{len(active_cats)}-F59E0B?style=for-the-badge" alt="Sub-Categories"></a>\n'
        '  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security_Gate-Static_%2B_AI_Audit-090D16?style=for-the-badge" alt="Security Audit"></a>\n'
        '  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-64748B?style=for-the-badge" alt="MIT License"></a>\n'
        "</p>\n\n"
    )
    summary_line = ui["stats"].format(
        skills=len(skills),
        mcps=len(mcps),
        active_cats=len(active_cats),
        total_cats=len(categories),
    )
    return f"{badges}{summary_line}"


def _render_categorized_section(
    *,
    entries: list[dict],
    kind: str,
    locale: str,
    categories: list[dict],
) -> str:
    ui = UI_STRINGS[locale]
    anchor_prefix = "skills" if kind == "skill" else "mcps"
    back_anchor = "#catalog-skills" if kind == "skill" else "#catalog-mcps"
    back_label = ui["back_skill"] if kind == "skill" else ui["back_mcp"]

    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        cid = entry.get("category", "")
        grouped.setdefault(cid, []).append(entry)

    populated_cats = [c for c in categories if grouped.get(c["id"])]
    empty_cats = [c for c in categories if not grouped.get(c["id"])]

    blocks: list[str] = []

    if not populated_cats:
        blocks.append(ui["empty_skill"] if kind == "skill" else ui["empty_mcp"])
    else:
        # Compact clickable pill bar of all active sub-categories, sorted by count desc then order
        top_sorted = sorted(populated_cats, key=lambda c: (-len(grouped[c["id"]]), c["order"], c["id"]))
        pill_links = []
        for cat in top_sorted:
            cid = cat["id"]
            cname = cat["names"].get(locale) or cat["names"].get("en", cid)
            cnt = len(grouped[cid])
            pill_links.append(f"[{cat['icon']} {cname} (`{cnt}`)](#{anchor_prefix}-{cid})")
        nav_block = f"{ui['nav_title']}\n\n" + " · ".join(pill_links)
        blocks.append(nav_block)

        for cat in populated_cats:
            cid = cat["id"]
            cname = cat["names"].get(locale) or cat["names"].get("en", cid)
            cdesc = cat["descriptions"].get(locale) or cat["descriptions"].get("en", "")
            items = grouped[cid]
            sec_lines = [
                f'<a id="{anchor_prefix}-{cid}"></a>',
                f"#### {cat['icon']} {cname} ({len(items)})",
                "",
                f"_{cdesc}_",
                "",
                f"| {ui['col_name']} | {ui['col_summary']} | {ui['col_license']} | {ui['col_stars']} | {ui['col_audit']} |",
                "| --- | --- | --- | ---: | --- |",
            ]
            for e in items:
                stars = (e.get("rating_signals") or {}).get("github_stars")
                stars_str = f"{stars:,}" if isinstance(stars, int) else "—"
                audit = e.get("audit") or {}
                verdict = audit.get("verdict", "PASS")
                adate = audit.get("date", "")
                path = e["path"]
                audit_str = f"[`{verdict}`]({path}/AUDIT.md) ({adate})"
                name = _localized_entry_field(e, locale, "name").replace("|", "\\|")
                summary = _localized_entry_field(e, locale, "summary").replace("|", "\\|").replace("\n", " ")
                sec_lines.append(
                    f"| [{name}]({path}) | {summary} | `{e.get('license_spdx', 'unknown')}` | {stars_str} | {audit_str} |"
                )
            sec_lines.extend(["", f"[{back_label}]({back_anchor})"])
            blocks.append("\n".join(sec_lines))

    if empty_cats:
        summary_text = ui["more_cats_summary"].format(count=len(empty_cats))
        hint_text = ui["more_cats_hint"].format(url=RECOMMEND_ISSUE_URL)
        cat_items = []
        for cat in empty_cats:
            cid = cat["id"]
            cname = cat["names"].get(locale) or cat["names"].get("en", cid)
            cdesc = cat["descriptions"].get(locale) or cat["descriptions"].get("en", "")
            cat_items.append(f"- {cat['icon']} **{cname}** (`{cid}`) — {cdesc}")
        details_block = "\n".join(
            [
                "<details>",
                f"<summary>{summary_text}</summary>",
                "",
                hint_text,
                "",
                *cat_items,
                "",
                "</details>",
            ]
        )
        blocks.append(details_block)

    return "\n\n".join(blocks)


def _replace_marker_block(text: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    new_block = f"{start}\n{replacement}\n{end}"
    if not pattern.search(text):
        raise ValueError(f"Missing marker pair {start} .. {end}")
    return pattern.sub(lambda _: new_block, text, count=1)


def _render_readme_content(
    readme_text: str,
    *,
    locale: str,
    skills: list[dict],
    mcps: list[dict],
    categories: list[dict],
    rejected_count: int = 0,
) -> str:
    out = readme_text
    if STATS_START in out and STATS_END in out:
        out = _replace_marker_block(
            out,
            STATS_START,
            STATS_END,
            _render_stats_line(
                locale=locale,
                skills=skills,
                mcps=mcps,
                categories=categories,
                rejected_count=rejected_count,
            ),
        )
    out = _replace_marker_block(
        out,
        SKILLS_START,
        SKILLS_END,
        _render_categorized_section(
            entries=skills, kind="skill", locale=locale, categories=categories
        ),
    )
    out = _replace_marker_block(
        out,
        MCPS_START,
        MCPS_END,
        _render_categorized_section(
            entries=mcps, kind="mcp", locale=locale, categories=categories
        ),
    )
    return out


def validate_repository(repo_root: Path = REPO_ROOT, sync_index: bool = False) -> tuple[list[str], dict]:
    global REPO_ROOT
    prev_root = REPO_ROOT
    REPO_ROOT = repo_root.resolve()
    errors: list[str] = []

    try:
        categories, categories_by_id = _load_categories(REPO_ROOT, errors)

        rejected_count = 0
        rejected_path = REPO_ROOT / "catalog" / "rejected.json"
        if rejected_path.is_file():
            rej = _load_json(rejected_path, errors)
            if rej is not None:
                if not isinstance(rej.get("entries"), list):
                    errors.append("catalog/rejected.json: 'entries' must be a list")
                else:
                    rejected_count = len(rej["entries"])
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
                entry = _validate_entry(child, kind, categories_by_id, errors)
                if entry is not None:
                    bucket.append(entry)

        def sort_key(item: dict) -> tuple[int, str]:
            stars = (item.get("rating_signals") or {}).get("github_stars")
            return (-(stars if isinstance(stars, int) else 0), item["id"])

        skills.sort(key=sort_key)
        mcps.sort(key=sort_key)

        by_category = {
            "skills": {},
            "mcps": {},
        }
        for e in skills:
            by_category["skills"].setdefault(e["category"], []).append(e["id"])
        for e in mcps:
            by_category["mcps"].setdefault(e["category"], []).append(e["id"])

        index_data = {
            "schema_version": 2,
            "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "counts": {
                "skills": len(skills),
                "mcps": len(mcps),
                "total": len(skills) + len(mcps),
                "registered_categories": len(categories),
                "active_categories": len({e["category"] for e in skills + mcps if e.get("category")}),
            },
            "categories": categories,
            "by_category": by_category,
            "skills": skills,
            "mcps": mcps,
        }

        bundles_path = REPO_ROOT / "catalog" / "bundles.json"
        if bundles_path.is_file():
            bdata = _load_json(bundles_path, errors)
            if bdata is not None:
                skill_map = {e["id"]: e for e in skills}
                mcp_ids = {e["id"] for e in mcps}
                for b in bdata.get("bundles") or []:
                    bid = b.get("id", "<unknown>")
                    for sid in b.get("skills") or []:
                        if sid not in skill_map:
                            errors.append(f"catalog/bundles.json: bundle '{bid}' references unknown skill '{sid}'")
                        elif skill_map[sid].get("distribution_mode") != "vendored":
                            errors.append(f"catalog/bundles.json: bundle '{bid}' skill '{sid}' must be vendored")
                    for mid in b.get("mcps") or []:
                        if mid not in mcp_ids:
                            errors.append(f"catalog/bundles.json: bundle '{bid}' references unknown mcp '{mid}'")

        index_path = REPO_ROOT / "catalog" / "index.json"

        if sync_index:
            index_path.parent.mkdir(parents=True, exist_ok=True)
            index_path.write_text(
                json.dumps(index_data, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            for locale, filename in LOCALE_READMES:
                rpath = REPO_ROOT / filename
                if not rpath.is_file():
                    continue
                try:
                    updated = _render_readme_content(
                        rpath.read_text(encoding="utf-8"),
                        locale=locale,
                        skills=skills,
                        mcps=mcps,
                        categories=categories,
                        rejected_count=rejected_count,
                    )
                    rpath.write_text(updated, encoding="utf-8")
                except ValueError as exc:
                    errors.append(f"{filename}: {exc}")
        else:
            if not index_path.is_file():
                errors.append("catalog/index.json: missing file (run with --sync-index)")
            else:
                existing = _load_json(index_path, errors)
                if existing is not None:
                    if (
                        existing.get("skills") != skills
                        or existing.get("mcps") != mcps
                        or existing.get("categories") != categories
                        or existing.get("by_category") != by_category
                    ):
                        errors.append(
                            "catalog/index.json is out of sync with skills/, mcps/, or catalog/categories.json (run --sync-index)"
                        )

            for locale, filename in LOCALE_READMES:
                rpath = REPO_ROOT / filename
                if not rpath.is_file():
                    if filename == "README.md":
                        errors.append("README.md: missing file")
                    continue
                current = rpath.read_text(encoding="utf-8")
                try:
                    expected = _render_readme_content(
                        current,
                        locale=locale,
                        skills=skills,
                        mcps=mcps,
                        categories=categories,
                        rejected_count=rejected_count,
                    )
                except ValueError as exc:
                    errors.append(f"{filename}: {exc}")
                    continue
                if current != expected:
                    errors.append(
                        f"{filename} catalog sections are out of sync (run python -X utf8 scripts/validate_repo.py --sync-index)"
                    )
    finally:
        REPO_ROOT = prev_root

    return errors, index_data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate IteraCompute/agent-skills-mcp repository.")
    parser.add_argument(
        "--sync-index",
        action="store_true",
        help="Regenerate catalog/index.json and all localized README catalog sections",
    )
    parser.add_argument("--repo-root", default=str(REPO_ROOT), help="Repository root path")
    args = parser.parse_args(argv)

    errors, index_data = validate_repository(Path(args.repo_root), sync_index=args.sync_index)
    counts = index_data["counts"]
    print(
        f"Validated skills={counts['skills']}, mcps={counts['mcps']}, "
        f"total={counts['total']}, active_categories={counts['active_categories']}/{counts['registered_categories']} "
        f"| errors={len(errors)}"
    )
    for err in errors:
        print(f"  ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
