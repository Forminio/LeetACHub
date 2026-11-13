#!/usr/bin/env python3
"""把 leetcode.cn 上已 AC 的题目代码同步到本仓库（每道题只保留最新一次 AC）。"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from config import Config

# ---------------- 路径 / 配置 ----------------
CFG = Config.load()
BASE_DIR = CFG.root
rel = CFG.rel

GRAPHQL_URL = "https://leetcode.cn/graphql/"
TIMEOUT = 30
RETRY_TIMES = 3
RETRY_DELAY = 1.0

PAGE_SIZE = CFG.page_size            # 提交记录每页条数
MAX_PAGES = CFG.max_pages            # 提交记录 offset 上限 2000，实际约第 101 页自动停
PROBLEM_PAGE_SIZE = 100              # 题库每页条数
MAX_PROBLEM_PAGES = 60               # 最多 60 页 x 100 题
MAX_NEW_PER_RUN = CFG.max_new_per_run  # 单次最多写入多少道题
DETAIL_DELAY = CFG.detail_delay      # 两次取代码之间的间隔（秒）
LOOKUP_DELAY = CFG.lookup_delay      # 按题补查提交记录的间隔（秒）
RATE_LIMIT_WAIT = CFG.rate_limit_wait
RATE_LIMIT_RETRIES = CFG.rate_limit_retries

SYNCED_FILE = CFG.synced_file
SOLUTIONS_DIR = CFG.solutions_dir
README_FILE = CFG.readme_file
INDEX_FILE = CFG.index_file
TOPIC_FILE = CFG.topic_index_file

TOPICS_START = "<!-- LEETCODE_TOPICS_START -->"
TOPICS_END = "<!-- LEETCODE_TOPICS_END -->"

ACCEPTED_STATUS = {"Accepted", "通过"}
DIFFICULTY_CN = {"Easy": "简单", "Medium": "中等", "Hard": "困难"}
DIFFICULTY_COLORS = {"Easy": "#00B8A3", "Medium": "#FFC01E", "Hard": "#FF375F"}
UNCATEGORIZED = "未分类"

LANG_EXT = {
    "java": "java",
    "python3": "py",
    "python": "py",
    "pythondata": "py",
    "cpp": "cpp",
    "c": "c",
    "csharp": "cs",
    "golang": "go",
    "javascript": "js",
    "typescript": "ts",
    "rust": "rs",
    "kotlin": "kt",
    "swift": "swift",
    "php": "php",
    "ruby": "rb",
    "scala": "scala",
    "dart": "dart",
    "elixir": "ex",
    "erlang": "erl",
    "racket": "rkt",
    "mysql": "sql",
    "mssql": "sql",
    "oraclesql": "sql",
    "bash": "sh",
}

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)
CST = timezone(timedelta(hours=8))

# 题库里已 AC 的题目总数（平台「已解答」口径），写进 README 概览表
AC_TOTAL = 0

# ---------------- GraphQL ----------------
USER_STATUS_QUERY = """
query userStatus {
  userStatus {
    isSignedIn
    username
  }
}
"""

SUBMISSION_LIST_QUERY = """
query submissionList($offset: Int!, $limit: Int!) {
  submissionList(offset: $offset, limit: $limit) {
    hasNext
    submissions {
      id
      title
      statusDisplay
      lang
    }
  }
}
"""

QUESTION_SUBMISSION_QUERY = """
query submissionList($offset: Int!, $limit: Int!, $questionSlug: String) {
  submissionList(offset: $offset, limit: $limit, questionSlug: $questionSlug) {
    hasNext
    submissions {
      id
      title
      statusDisplay
      lang
    }
  }
}
"""

PROBLEMSET_QUERY = """
query problemsetQuestionList($categorySlug: String, $skip: Int, $limit: Int, $filters: QuestionListFilterInput) {
  problemsetQuestionList(categorySlug: $categorySlug, skip: $skip, limit: $limit, filters: $filters) {
    questions {
      frontendQuestionId
      titleSlug
      title
      titleCn
      difficulty
      topicTags {
        name
        nameTranslated
      }
    }
  }
}
"""

DETAIL_QUERY = """
query submissionDetail($submissionId: ID!) {
  submissionDetail(submissionId: $submissionId) {
    code
  }
}
"""

_failed_detail_fields: set[str] = set()
_rate_limited = False

def log(msg: str) -> None:
    print(f"[{datetime.now(CST).strftime('%Y-%m-%d %H:%M:%S')} CST] {msg}", flush=True)

def fail(msg: str) -> None:
    log(f"[ERROR] {msg}")
    sys.exit(1)

def safe_int(value) -> int:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return 0

def normalize_title(title: str) -> str:
    """把标题/slug 归一化成同一个 key：去题号前缀、去空白与连字符、转小写。"""
    text = (title or "").strip().lower()
    text = re.sub(r"^\d+\s*[.、]\s*", "", text)
    text = re.sub(r"[\s\-_]+", "", text)
    return text

def load_config() -> dict:
    session = (os.environ.get("LEETCODE_SESSION") or "").strip()
    csrf = (os.environ.get("LEETCODE_CSRFTOKEN") or "").strip()
    username = (os.environ.get("LEETCODE_USERNAME") or "").strip()
    if not session or not csrf:
        fail("缺少环境变量 LEETCODE_SESSION 或 LEETCODE_CSRFTOKEN")
    return {"session": session, "csrf": csrf, "username": username}

def build_headers(cfg: dict) -> dict:
    referer = (
        f"https://leetcode.cn/u/{cfg['username']}/"
        if cfg.get("username")
        else "https://leetcode.cn/"
    )
    return {
        "Content-Type": "application/json",
        "User-Agent": UA,
        "Origin": "https://leetcode.cn",
        "Referer": referer,
        "Accept-Language": "zh-CN,zh;q=0.9",
        "x-csrftoken": cfg["csrf"],
        "Cookie": f"LEETCODE_SESSION={cfg['session']}; csrftoken={cfg['csrf']}",
    }

def graphql(query: str, variables: dict, headers: dict) -> dict | None:
    global _rate_limited
    payload = {"query": query, "variables": variables}
    last_error = ""
    attempts = 0
    limited = 0

    while attempts < RETRY_TIMES:
        attempts += 1
        try:
            resp = requests.post(GRAPHQL_URL, json=payload, headers=headers, timeout=TIMEOUT)
        except requests.RequestException as exc:
            last_error = str(exc)
            time.sleep(RETRY_DELAY * attempts)
            continue

        if resp.status_code == 429:
            limited += 1
            if limited > RATE_LIMIT_RETRIES:
                _rate_limited = True
                log("[WARN] 持续被限流，本轮提前结束取代码")
                return None
            log(f"[WARN] 触发访问频率限制，等待 {RATE_LIMIT_WAIT}s 后重试")
            time.sleep(RATE_LIMIT_WAIT)
            attempts -= 1
            continue

        if resp.status_code != 200:
            log(f"[WARN] GraphQL 返回 {resp.status_code}: {resp.text[:400]}")
            if resp.status_code == 400:
                return None
            time.sleep(RETRY_DELAY * attempts)
            continue

        try:
            body = resp.json()
        except ValueError:
            last_error = "响应不是合法 JSON"
            time.sleep(RETRY_DELAY * attempts)
            continue

        if body.get("errors"):
            detail = json.dumps(body["errors"], ensure_ascii=False)
            if "访问限制" in detail or "too many" in detail.lower():
                limited += 1
                if limited > RATE_LIMIT_RETRIES:
                    _rate_limited = True
                    log("[WARN] 持续被限流，本轮提前结束取代码")
                    return None
                log(f"[WARN] 触发访问频率限制，等待 {RATE_LIMIT_WAIT}s 后重试")
                time.sleep(RATE_LIMIT_WAIT)
                attempts -= 1
                continue
            log(f"[WARN] GraphQL 错误: {detail[:400]}")
            return None

        return body.get("data") or {}

    log(f"[WARN] 请求失败: {last_error or '未知错误'}")
    return None

def ensure_signed_in(headers: dict) -> str:
    data = graphql(USER_STATUS_QUERY, {}, headers)
    status = (data or {}).get("userStatus") or {}
    if not status.get("isSignedIn"):
        fail("Cookie 失效或未登录，请重新获取 LEETCODE_SESSION / LEETCODE_CSRFTOKEN")
    username = status.get("username") or ""
    log(f"登录状态正常，账号: {username or '未知'}")
    return username

def fetch_recent_submissions(headers: dict) -> list[dict]:
    items: list[dict] = []
    offset = 0
    for page in range(1, MAX_PAGES + 1):
        data = graphql(SUBMISSION_LIST_QUERY, {"offset": offset, "limit": PAGE_SIZE}, headers)
        if not data:
            break
        block = data.get("submissionList") or {}
        subs = block.get("submissions") or []
        log(f"第 {page} 页获取 {len(subs)} 条提交")
        for sub in subs:
            items.append(
                {
                    "id": str(sub.get("id") or ""),
                    "title": sub.get("title") or "",
                    "status": sub.get("statusDisplay") or "",
                    "lang": (sub.get("lang") or "").lower(),
                }
            )
        if not subs or not block.get("hasNext"):
            break
        offset += PAGE_SIZE
    return items

def build_problem_info(q: dict) -> dict:
    title_cn = q.get("titleCn") or ""
    return {
        "slug": q.get("titleSlug") or "",
        "title": title_cn or q.get("title") or "",
        "frontend_id": str(q.get("frontendQuestionId") or ""),
        "difficulty": (q.get("difficulty") or "").strip().capitalize(),
        "tags": [
            t.get("nameTranslated") or t.get("name")
            for t in (q.get("topicTags") or [])
            if t.get("nameTranslated") or t.get("name")
        ],
    }

def fetch_ac_problems(headers: dict) -> tuple[dict[str, dict], list[dict]]:
    """以题库「已通过」列表为权威题源。

    返回 (标题 -> 题目信息 的映射, 已 AC 题目列表)。
    提交记录只用来补每道题最新的 submission_id，不再作为题源。
    """
    mapping: dict[str, dict] = {}
    problems: dict[str, dict] = {}

    for page in range(MAX_PROBLEM_PAGES):
        variables = {
            "categorySlug": "",
            "skip": page * PROBLEM_PAGE_SIZE,
            "limit": PROBLEM_PAGE_SIZE,
            "filters": {"status": "AC"},
        }
        data = graphql(PROBLEMSET_QUERY, variables, headers)
        if not data:
            break
        questions = (data.get("problemsetQuestionList") or {}).get("questions") or []
        if not questions:
            break
        for q in questions:
            info = build_problem_info(q)
            if not info["slug"]:
                continue
            problems.setdefault(info["slug"], info)
            for key in (
                normalize_title(q.get("titleCn") or ""),
                normalize_title(q.get("title") or ""),
                normalize_title(info["slug"]),
            ):
                if key:
                    mapping.setdefault(key, info)
        if len(questions) < PROBLEM_PAGE_SIZE:
            break

    return mapping, list(problems.values())

def fetch_question_map(headers: dict, status: str | None) -> dict:
    """全量题库映射，仅在提交记录完全匹配不上时兜底使用。"""
    mapping: dict[str, dict] = {}
    filters = {"status": status} if status else None
    for page in range(MAX_PROBLEM_PAGES):
        variables = {
            "categorySlug": "",
            "skip": page * PROBLEM_PAGE_SIZE,
            "limit": PROBLEM_PAGE_SIZE,
            "filters": filters,
        }
        data = graphql(PROBLEMSET_QUERY, variables, headers)
        if not data:
            break
        questions = (data.get("problemsetQuestionList") or {}).get("questions") or []
        if not questions:
            break
        for q in questions:
            info = build_problem_info(q)
            for key in (
                normalize_title(q.get("titleCn") or ""),
                normalize_title(q.get("title") or ""),
                normalize_title(info["slug"]),
            ):
                if key:
                    mapping.setdefault(key, info)
        if len(questions) < PROBLEM_PAGE_SIZE:
            break
    return mapping

def fetch_latest_submission(slug: str, headers: dict) -> dict | None:
    """按题目单独查最新一次 AC 提交（用于提交记录窗口外的题目）。"""
    if _rate_limited:
        return None
    data = graphql(
        QUESTION_SUBMISSION_QUERY,
        {"offset": 0, "limit": 20, "questionSlug": slug},
        headers,
    )
    block = (data or {}).get("submissionList") or {}
    for sub in block.get("submissions") or []:
        if (sub.get("statusDisplay") or "") in ACCEPTED_STATUS:
            return {
                "id": str(sub.get("id") or ""),
                "lang": (sub.get("lang") or "").lower(),
            }
    return None

def normalize_records(submissions: list[dict], question_map: dict) -> tuple[list[dict], list[str]]:
    records: list[dict] = []
    unmatched: list[str] = []
    for sub in submissions:
        if sub["status"] not in ACCEPTED_STATUS:
            continue
        info = question_map.get(normalize_title(sub["title"]))
        if not info:
            unmatched.append(sub["title"])
            continue
        records.append(
            {
                "id": sub["id"],
                "rank": safe_int(sub["id"]),
                "lang": sub["lang"],
                "title": info["title"] or sub["title"],
                "slug": info["slug"],
                "frontend_id": info["frontend_id"],
                "difficulty": info["difficulty"],
                "tags": info["tags"],
            }
        )
    if unmatched:
        log(f"[WARN] 共 {len(unmatched)} 条 AC 提交未匹配到题目，示例: {unmatched[:5]}")
    return records, unmatched

def pick_latest(records: list[dict]) -> dict[str, dict]:
    """同一道题多次 AC 时，只保留 submission_id 最大（最新）的那一次。"""
    latest: dict[str, dict] = {}
    for rec in records:
        slug = rec["slug"]
        if not slug:
            continue
        current = latest.get(slug)
        if current is None or rec["rank"] > current["rank"]:
            latest[slug] = rec
    return latest

# ---------------- 本地状态 ----------------
def load_synced() -> dict:
    if not SYNCED_FILE.exists():
        return {}
    try:
        raw = json.loads(SYNCED_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if isinstance(raw, dict) and isinstance(raw.get("items"), dict):
        return {k: v for k, v in raw["items"].items() if isinstance(v, dict)}
    if isinstance(raw, dict):
        return {k: v for k, v in raw.items() if isinstance(v, dict)}
    if isinstance(raw, list):
        out = {}
        for item in raw:
            if isinstance(item, dict) and item.get("submission_id"):
                out[str(item["submission_id"])] = item
        return out
    return {}

def save_synced(items: dict, ac_total: int = 0) -> None:
    payload = {
        "updated_at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S"),
        "ac_total": ac_total or AC_TOTAL,
        "items": items,
    }
    SYNCED_FILE.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

def synced_rank_by_slug(items: dict) -> dict[str, int]:
    out: dict[str, int] = {}
    for submission_id, item in items.items():
        slug = item.get("slug")
        if not slug:
            continue
        out[slug] = max(out.get(slug, 0), safe_int(submission_id))
    return out

# ---------------- 拉代码 / 落盘 ----------------
def fetch_submission_code(submission_id: str, headers: dict) -> str:
    if "submissionDetail" in _failed_detail_fields:
        return ""
    data = graphql(DETAIL_QUERY, {"submissionId": str(submission_id)}, headers)
    if not data:
        if not _rate_limited:
            _failed_detail_fields.add("submissionDetail")
        return ""
    code = (data.get("submissionDetail") or {}).get("code")
    return (code or "").strip()

def problem_dir_name(rec: dict) -> str:
    fid = re.sub(r"\s+", "", str(rec.get("frontend_id") or ""))
    fid = fid.zfill(4) if fid.isdigit() else (fid or "0000")
    return f"{fid}-{rec['slug']}"

def write_solution(directory: Path, lang: str, code: str) -> str:
    ext = LANG_EXT.get(lang, "txt")
    directory.mkdir(parents=True, exist_ok=True)
    for old in directory.glob("solution.*"):
        if old.name != f"solution.{ext}":
            old.unlink()
    path = directory / f"solution.{ext}"
    path.write_text(code.rstrip() + "\n", encoding="utf-8")
    return path.name

def write_problem_readme(directory: Path, rec: dict, solution_name: str) -> None:
    title = rec.get("title") or rec["slug"]
    diff = DIFFICULTY_CN.get(rec.get("difficulty") or "", rec.get("difficulty") or "未知")
    tags = "、".join(rec.get("tags") or []) or "无"
    content = f"""# {rec.get('frontend_id') or ''}. {title}

- 难度：{diff}
- 标签：{tags}
- 语言：{rec.get('lang') or '未知'}
- 链接：https://leetcode.cn/problems/{rec['slug']}/

## 代码

见 [{solution_name}]({solution_name})
"""
    (directory / "README.md").write_text(content, encoding="utf-8")

# ---------------- 索引 / README ----------------
def sorted_items(items: dict) -> list[dict]:
    """按题号升序；LCR / LCP / 面试题这类非数字编号排在最后。"""
    rows = [
        item
        for item in items.values()
        if isinstance(item, dict) and item.get("slug") and item.get("dir")
    ]

    def sort_key(item: dict):
        fid = str(item.get("frontend_id") or "")
        if fid.isdigit():
            return (0, int(fid), "")
        return (1, 0, fid)

    rows.sort(key=sort_key)
    return rows

def build_stats(items: dict) -> dict:
    """汇总概览需要的数字：已同步数、题库 AC 上限、各难度数量、更新时间。"""
    rows = sorted_items(items)
    counts = {"Easy": 0, "Medium": 0, "Hard": 0}
    for item in rows:
        key = item.get("difficulty") or ""
        if key in counts:
            counts[key] += 1
    return {
        "total": len(rows),
        "ac_total": AC_TOTAL or CFG.progress_ac_total,
        "easy": counts["Easy"],
        "medium": counts["Medium"],
        "hard": counts["Hard"],
        "updated": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S"),
    }


def build_dashboard_html(stats: dict) -> str:
    """README 顶部概览：纯 HTML + 内联样式，GitHub 可直接渲染。"""
    total = int(stats.get("total") or 0)
    ac_total = int(stats.get("ac_total") or 0)
    counts = {
        "Easy": int(stats.get("easy") or 0),
        "Medium": int(stats.get("medium") or 0),
        "Hard": int(stats.get("hard") or 0),
    }
    updated = stats.get("updated") or datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S")

    percent = min(total / ac_total * 100, 100.0) if ac_total else 0.0
    counted = sum(counts.values()) or 1
    segments = "".join(
        f'<div style="width:{counts[key] / counted * 100:.2f}%;height:100%;'
        f'background-color:{DIFFICULTY_COLORS[key]};"></div>'
        for key in ("Easy", "Medium", "Hard")
        if counts[key]
    )
    legend = "".join(
        f'<span style="white-space:nowrap;">'
        f'<span style="display:inline-block;width:8px;height:8px;border-radius:50%;'
        f'background-color:{DIFFICULTY_COLORS[key]};margin-right:6px;"></span>'
        f'{DIFFICULTY_CN[key]} <strong>{counts[key]}</strong></span>'
        for key in ("Easy", "Medium", "Hard")
    )
    return (
        '<div style="max-width:640px;padding:16px 20px;border:1px solid rgba(140,140,140,0.3);'
        'border-radius:12px;">'
        '<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:10px;">'
        f'<span style="font-size:28px;font-weight:700;line-height:1.1;">{percent:.1f}%</span>'
        f'<span style="font-size:14px;color:#8b949e;">{total} / {ac_total}</span>'
        '</div>'
        '<div style="height:12px;border-radius:6px;background-color:#e0e0e0;overflow:hidden;">'
        f'<div style="display:flex;height:100%;width:{percent:.2f}%;border-radius:6px;'
        f'overflow:hidden;">{segments}</div>'
        '</div>'
        '<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:10px;'
        'font-size:13px;color:#8b949e;">' + legend + '</div>'
        f'<div style="margin-top:6px;font-size:12px;color:#8b949e;">最近更新 {updated}</div>'
        '</div>'
    )


def build_overview(items: dict) -> str:
    """README 顶部概览面板，替代原来的 Markdown 统计表。"""
    return build_dashboard_html(build_stats(items))

def build_problem_index(items: dict) -> str:
    rows = sorted_items(items)
    solutions_rel = rel(SOLUTIONS_DIR)
    lines = [
        "# 按题号索引",
        "",
        f"共 {len(rows)} 道题目，点击题目名进入对应目录。",
        "",
        f"按专题查看：[{TOPIC_FILE.name}]({TOPIC_FILE.name})",
        "",
        "| 编号 | 题目 | 难度 | 标签 | 语言 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for item in rows:
        diff = DIFFICULTY_CN.get(item.get("difficulty") or "", item.get("difficulty") or "-")
        tags = "、".join(item.get("tags") or []) or "-"
        title = item.get("title") or item["slug"]
        link = f"../{solutions_rel}/{item['dir']}/"
        lines.append(
            f"| {item.get('frontend_id') or '-'} | [{title}]({link}) | {diff} | {tags} | "
            f"{item.get('lang') or '-'} |"
        )
    return "\n".join(lines) + "\n"

def write_problem_index(items: dict) -> None:
    INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
    INDEX_FILE.write_text(build_problem_index(items), encoding="utf-8")

def group_by_topic(items: dict) -> list[tuple[str, list[dict]]]:
    """按标签分组，题数多的专题在前；没有标签的归入「未分类」并排在最后。"""
    groups: dict[str, list[dict]] = {}
    for item in sorted_items(items):
        tags = item.get("tags") or []
        for tag in tags:
            groups.setdefault(tag, []).append(item)
        if not tags:
            groups.setdefault(UNCATEGORIZED, []).append(item)

    named = sorted(
        ((tag, members) for tag, members in groups.items() if tag != UNCATEGORIZED),
        key=lambda kv: (-len(kv[1]), kv[0]),
    )
    if UNCATEGORIZED in groups:
        named.append((UNCATEGORIZED, groups[UNCATEGORIZED]))
    return named

def build_topic_index(items: dict) -> str:
    """按专题（题目标签）生成的索引，供 docs/problems-by-topic.md 使用。"""
    rows = sorted_items(items)
    groups = group_by_topic(items)
    topic_total = len(groups) - sum(1 for tag, _ in groups if tag == UNCATEGORIZED)
    solutions_rel = rel(SOLUTIONS_DIR)

    # 标签里带括号、空格、连字符时 GitHub 自动锚点会失真，统一用显式 ASCII 锚点
    lines = [
        "# 按专题索引",
        "",
        f"共 {len(rows)} 道题目，覆盖 {topic_total} 个专题。同一道题可能有多个标签，"
        "因此各专题题数之和会大于题目总数。",
        "",
        f"按题号查看：[{INDEX_FILE.name}]({INDEX_FILE.name})",
        "",
        '<a id="topic-summary"></a>',
        "",
        "## 专题速览",
        "",
        "| 专题 | 题数 | 简单 | 中等 | 困难 |",
        "| --- | --- | --- | --- | --- |",
    ]

    for idx, (tag, members) in enumerate(groups, 1):
        counts = {"Easy": 0, "Medium": 0, "Hard": 0}
        for item in members:
            key = item.get("difficulty") or ""
            if key in counts:
                counts[key] += 1
        lines.append(
            f"| [{tag}](#topic-{idx}) | {len(members)} | {counts['Easy']} | "
            f"{counts['Medium']} | {counts['Hard']} |"
        )

    for idx, (tag, members) in enumerate(groups, 1):
        lines.extend(
            [
                "",
                f'<a id="topic-{idx}"></a>',
                "",
                f"## {tag}",
                "",
                f"共 {len(members)} 道 · [返回专题速览](#topic-summary)",
                "",
                "| 编号 | 题目 | 难度 |",
                "| --- | --- | --- |",
            ]
        )
        for item in members:
            diff = DIFFICULTY_CN.get(item.get("difficulty") or "", item.get("difficulty") or "-")
            title = item.get("title") or item["slug"]
            link = f"../{solutions_rel}/{item['dir']}/"
            lines.append(f"| {item.get('frontend_id') or '-'} | [{title}]({link}) | {diff} |")

    return "\n".join(lines) + "\n"

def write_topic_index(items: dict) -> None:
    TOPIC_FILE.parent.mkdir(parents=True, exist_ok=True)
    TOPIC_FILE.write_text(build_topic_index(items), encoding="utf-8")

def target_readme() -> Path:
    """统一使用大写 README.md；仓库里若还是小写 readme.md 就改名。"""
    if README_FILE.exists():
        return README_FILE
    lower = BASE_DIR / "readme.md"
    if lower.exists():
        lower.replace(README_FILE)
        log("已把 readme.md 重命名为 README.md")
    return README_FILE

def update_root_readme(index_md: str) -> None:
    path = target_readme()
    block = f"{TOPICS_START}\n## 同步概览\n\n{index_md}\n{TOPICS_END}"
    if path.exists():
        text = path.read_text(encoding="utf-8")
    else:
        text = "# LeetCode Daily\n\n每日自动同步 leetcode.cn 上已 AC 的题目代码。\n\n"
    if TOPICS_START in text and TOPICS_END in text:
        head = text.split(TOPICS_START, 1)[0]
        tail = text.split(TOPICS_END, 1)[1]
        new_text = head + block + tail
    else:
        new_text = text.rstrip() + "\n\n" + block + "\n"
    path.write_text(new_text, encoding="utf-8")

# ---------------- 主流程 ----------------
def finalize(synced: dict) -> None:
    """落盘台账，再刷新进度条、README 概览与按题号 / 专题索引。"""
    save_synced(synced, AC_TOTAL)
    if CFG.progress_enabled:
        try:
            from gen_progress import generate

            generate(CFG, AC_TOTAL)
        except Exception as exc:  # 进度条失败不影响同步结果
            log(f"[WARN] 生成进度条失败: {exc}")
    update_root_readme(build_overview(synced))
    write_problem_index(synced)
    write_topic_index(synced)

def main() -> int:
    global AC_TOTAL

    cfg = load_config()
    headers = build_headers(cfg)
    ensure_signed_in(headers)

    question_map, problems = fetch_ac_problems(headers)
    if not problems:
        fail("题库已 AC 列表为空，请检查 Cookie 是否有效")
    AC_TOTAL = len(problems)
    log(f"题库已 AC 题目 {AC_TOTAL} 道，标题映射 {len(question_map)} 个键")

    submissions = fetch_recent_submissions(headers)
    log(f"共拉取到 {len(submissions)} 条提交记录")
    if not submissions:
        fail("没有拉取到任何提交记录，请检查 Cookie 是否有效")

    records, unmatched = normalize_records(submissions, question_map)
    if not records and unmatched:
        log("提交记录未匹配到题目，改用全量题库重新匹配")
        fallback_map = fetch_question_map(headers, None)
        log(f"全量题库映射加载完成，共 {len(fallback_map)} 个键")
        records, unmatched = normalize_records(submissions, fallback_map)

    latest = pick_latest(records)
    log(f"共解析到 {len(records)} 条 AC 提交，覆盖 {len(latest)} 道题目")

    synced = load_synced()
    synced_ranks = synced_rank_by_slug(synced)

    todo: list[dict] = []
    missing: list[str] = []
    looked_up = 0

    for problem in problems:
        slug = problem["slug"]
        rec = latest.get(slug)
        if rec is None:
            # 该题所有 AC 提交都在 2000 条窗口之外，按题目单独补查
            looked_up += 1
            found = fetch_latest_submission(slug, headers)
            time.sleep(LOOKUP_DELAY)
            if not found:
                missing.append(f"{problem['frontend_id']}. {problem['title']}")
                continue
            rec = dict(problem)
            rec["id"] = found["id"]
            rec["lang"] = found["lang"]
            rec["rank"] = safe_int(found["id"])
        previous = synced_ranks.get(slug)
        if previous is not None and previous >= rec["rank"]:
            continue
        todo.append(rec)

    if looked_up:
        log(f"按题补查 {looked_up} 道（提交记录窗口外的题目），其中 {len(missing)} 道没有 AC 提交")
    if missing:
        log(f"缺少提交记录的题目: {missing[:10]}")

    if not todo:
        log(f"没有需要同步的新 AC 记录（已同步 {len(synced)} / 题库 AC {AC_TOTAL}）")
        finalize(synced)
        return 0

    if len(todo) > MAX_NEW_PER_RUN:
        log(f"本次待同步 {len(todo)} 道，超过单次上限，本轮先处理 {MAX_NEW_PER_RUN} 道")
        todo.sort(key=lambda x: x["rank"], reverse=True)
        todo = todo[:MAX_NEW_PER_RUN]

    written = 0
    for rec in todo:
        code = fetch_submission_code(rec["id"], headers)
        if not code:
            if _rate_limited:
                log("[WARN] 已被限流，本轮提前结束，剩余题目下次继续")
                break
            log(f"[WARN] {rec['slug']} 未取到代码，跳过（下次会重试）")
            continue

        directory_name = problem_dir_name(rec)
        directory = SOLUTIONS_DIR / directory_name
        solution_name = write_solution(directory, rec["lang"], code)
        rec["dir"] = directory_name
        write_problem_readme(directory, rec, solution_name)

        for old_id in [k for k, v in synced.items() if v.get("slug") == rec["slug"]]:
            synced.pop(old_id, None)

        synced[rec["id"]] = {
            "slug": rec["slug"],
            "title": rec["title"],
            "frontend_id": rec["frontend_id"],
            "difficulty": rec["difficulty"],
            "tags": rec["tags"],
            "lang": rec["lang"],
            "dir": directory_name,
            "submission_id": rec["id"],
            "synced_at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S"),
        }
        written += 1
        log(f"已同步 {rec['frontend_id']}. {rec['title']} ({rec['lang']}) -> {rel(directory)}")
        time.sleep(DETAIL_DELAY)

    finalize(synced)
    log(f"本次同步 {written} 道，仓库累计 {len(synced)} / 题库 AC {AC_TOTAL} 道")
    return 0

if __name__ == "__main__":
    sys.exit(main())
