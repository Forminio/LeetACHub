#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""同步 LeetCode 中文站（leetcode.cn）的 AC 代码到仓库，并生成标签索引。

流程：
1. 读取 LEETCODE_SESSION / LEETCODE_CSRFTOKEN / LEETCODE_USERNAME；
2. 读取 synced_ids.json（不存在视为 {}），记录已同步的提交 ID；
3. 分页拉取最近提交，筛出 Accepted 且未同步的记录；
4. 逐条拉取代码、题号、slug、难度、标签，写入
   solutions/{四位题号}-{slug}/solution.{ext} 与同目录 README.md；
5. 按标签重写根 README.md 标记区间内的索引表格；
6. 保存 synced_ids.json。

运行环境：Python 3.12，依赖 requests。
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import requests

# ----------------------------- 常量配置 -----------------------------

BASE_URL = "https://leetcode.cn"
GRAPHQL_URL = f"{BASE_URL}/graphql/"
TIMEOUT = 30
PAGE_SIZE = 20
MAX_PAGES = 10            # 最多翻 10 页（200 条）
MAX_NEW_PER_RUN = 50      # 单次最多同步 50 条，避免首次运行过久

SYNCED_FILE = "synced_ids.json"
SOLUTIONS_DIR = "solutions"
README_FILE = "README.md"
TOPICS_START = "<!-- LEETCODE_TOPICS_START -->"
TOPICS_END = "<!-- LEETCODE_TOPICS_END -->"

BEIJING_TZ = ZoneInfo("Asia/Shanghai")
ACCEPTED_STATUS = {"Accepted", "通过"}
DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}

# 语言标识 -> 代码文件扩展名
LANG_EXT = {
    "python3": ".py",
    "python": ".py",
    "java": ".java",
    "cpp": ".cpp",
    "c": ".c",
    "csharp": ".cs",
    "javascript": ".js",
    "typescript": ".ts",
    "golang": ".go",
    "go": ".go",
    "ruby": ".rb",
    "swift": ".swift",
    "kotlin": ".kt",
    "scala": ".scala",
    "rust": ".rs",
    "php": ".php",
    "mysql": ".sql",
    "mssql": ".sql",
    "oraclesql": ".sql",
    "bash": ".sh",
    "racket": ".rkt",
    "erlang": ".erl",
    "elixir": ".ex",
    "dart": ".dart",
}

REQUIRED_ENV = ["LEETCODE_SESSION", "LEETCODE_CSRFTOKEN", "LEETCODE_USERNAME"]

# ----------------------------- GraphQL 语句 -----------------------------

# 带 titleSlug 的提交列表；若该字段在中文站不存在会自动降级为 BASIC 版本
SUBMISSION_LIST_QUERY = """
query submissionList($offset: Int!, $limit: Int!) {
  submissionList(offset: $offset, limit: $limit) {
    hasNext
    submissions {
      id
      title
      titleSlug
      timestamp
      statusDisplay
      lang
    }
  }
}
"""

SUBMISSION_LIST_BASIC_QUERY = """
query submissionList($offset: Int!, $limit: Int!) {
  submissionList(offset: $offset, limit: $limit) {
    hasNext
    submissions {
      id
      title
      timestamp
      statusDisplay
      lang
    }
  }
}
"""

SUBMISSION_DETAIL_QUERY = """
query submissionDetails($submissionId: Int!) {
  submissionDetails(submissionId: $submissionId) {
    code
    lang {
      name
    }
  }
}
"""

QUESTION_META_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    difficulty
    topicTags {
      name
    }
  }
}
"""

# ----------------------------- 通用工具 -----------------------------

def log(message: str) -> None:
    ts = datetime.now(BEIJING_TZ).strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {message}", flush=True)

def safe_int(value, default: int = 0) -> int:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return default

def load_config() -> dict:
    missing = [name for name in REQUIRED_ENV if not os.environ.get(name, "").strip()]
    if missing:
        print(f"[ERROR] 缺少必需的环境变量: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)
    return {name: os.environ[name].strip() for name in REQUIRED_ENV}

def build_headers(cfg: dict) -> dict:
    return {
        "Cookie": (
            f"LEETCODE_SESSION={cfg['LEETCODE_SESSION']}; "
            f"csrftoken={cfg['LEETCODE_CSRFTOKEN']}"
        ),
        "x-csrftoken": cfg["LEETCODE_CSRFTOKEN"],
        "Content-Type": "application/json",
        "Referer": f"{BASE_URL}/",
        "Origin": BASE_URL,
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        ),
    }

def graphql(operation: str, query: str, variables: dict, headers: dict, strict: bool = True):
    """执行 GraphQL 查询。

    strict=True  ：任何错误都打印并非零退出；
    strict=False ：只是打印警告并返回 None，供调用方降级处理。
    """
    payload = {"operationName": operation, "query": query, "variables": variables}
    try:
        resp = requests.post(GRAPHQL_URL, json=payload, headers=headers, timeout=TIMEOUT)
    except requests.RequestException as exc:
        print(f"[ERROR] GraphQL 请求异常({operation}): {exc}", file=sys.stderr)
        if strict:
            sys.exit(1)
        return None

    if resp.status_code != 200:
        print(f"[ERROR] GraphQL HTTP {resp.status_code} ({operation}): {resp.text[:200]}", file=sys.stderr)
        if strict:
            sys.exit(1)
        return None

    try:
        body = resp.json()
    except ValueError:
        print(f"[ERROR] GraphQL 响应非 JSON ({operation}): {resp.text[:200]}", file=sys.stderr)
        if strict:
            sys.exit(1)
        return None

    if body.get("errors"):
        print(f"[WARN] GraphQL errors ({operation}):", file=sys.stderr)
        print(json.dumps(body["errors"], ensure_ascii=False, indent=2), file=sys.stderr)
        if strict:
            sys.exit(1)
        return None

    return body.get("data") or {}

# ----------------------------- synced_ids.json -----------------------------

def load_synced() -> dict:
    """读取 synced_ids.json；不存在或格式异常时返回 {}。"""
    if not os.path.exists(SYNCED_FILE):
        log(f"{SYNCED_FILE} 不存在，视为空记录")
        return {}
    try:
        with open(SYNCED_FILE, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print(f"[WARN] 读取 {SYNCED_FILE} 失败，按空记录处理: {exc}", file=sys.stderr)
        return {}

    if not isinstance(data, dict):
        return {}

    # 兼容早期只存 id 的格式：值不是 dict 的条目丢弃，下次会重新同步
    clean = {str(k): v for k, v in data.items() if isinstance(v, dict)}
    return clean

def save_synced(synced: dict) -> None:
    with open(SYNCED_FILE, "w", encoding="utf-8") as fh:
        json.dump(synced, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    log(f"{SYNCED_FILE} 已更新，共 {len(synced)} 条记录")

# ----------------------------- 拉取提交 -----------------------------

def fetch_recent_submissions(headers: dict) -> tuple[list[dict], bool]:
    """分页拉取最近提交，返回 (记录列表, 是否带 titleSlug)。"""
    data = graphql("submissionList", SUBMISSION_LIST_QUERY,
                   {"offset": 0, "limit": PAGE_SIZE}, headers, strict=False)

    has_title_slug = data is not None
    query = SUBMISSION_LIST_QUERY
    if not has_title_slug:
        log("提交列表不支持 titleSlug，降级为基础字段（用题目标题反查 slug）")
        query = SUBMISSION_LIST_BASIC_QUERY
        data = graphql("submissionList", query, {"offset": 0, "limit": PAGE_SIZE}, headers, strict=True)

    records: list[dict] = []
    offset = 0
    for page in range(MAX_PAGES):
        if data is None:
            break
        container = data.get("submissionList") or {}
        records.extend(container.get("submissions") or [])
        if not container.get("hasNext"):
            break
        offset += PAGE_SIZE
        log(f"翻页 offset={offset}")
        data = graphql("submissionList", query,
                       {"offset": offset, "limit": PAGE_SIZE}, headers, strict=False)

    log(f"共拉取 {len(records)} 条提交记录")
    return records, has_title_slug

def load_title_slug_map(headers: dict) -> dict:
    """降级方案：用公开题库接口建立 标题 -> slug 映射。"""
    try:
        resp = requests.get(
            f"{BASE_URL}/api/problems/all/",
            headers={"Referer": f"{BASE_URL}/", "User-Agent": "Mozilla/5.0"},
            timeout=TIMEOUT,
        )
        pairs = (resp.json() or {}).get("stat_status_pairs") or []
    except (requests.RequestException, ValueError) as exc:
        print(f"[WARN] 获取题目标题映射失败: {exc}", file=sys.stderr)
        return {}

    mapping = {}
    for item in pairs:
        stat = item.get("stat") or {}
        title = (stat.get("question__title") or "").strip().lower()
        slug = stat.get("question__title_slug")
        if title and slug:
            mapping[title] = slug
    log(f"题目标题映射表载入 {len(mapping)} 条")
    return mapping

def fetch_submission_detail(submission_id: str, headers: dict) -> dict | None:
    """拉取单条提交的代码与语言。"""
    data = graphql("submissionDetails", SUBMISSION_DETAIL_QUERY,
                   {"submissionId": safe_int(submission_id)}, headers, strict=False)
    if not data:
        return None
    return data.get("submissionDetails") or None

def fetch_question_meta(slug: str, headers: dict) -> dict:
    """拉取题号 / 标题 / 难度 / 标签；失败时返回降级信息，保证代码仍能落盘。"""
    data = graphql("questionData", QUESTION_META_QUERY, {"titleSlug": slug}, headers, strict=False)
    question = (data or {}).get("question") or {}

    if not question:
        log(f"[WARN] 题目信息获取失败，使用降级信息: {slug}")
        return {
            "frontend_id": "0",
            "title": slug,
            "difficulty": "Unknown",
            "tags": [],
        }

    return {
        "frontend_id": str(question.get("questionFrontendId") or "0"),
        "title": question.get("title") or slug,
        "difficulty": question.get("difficulty") or "Unknown",
        "tags": [t.get("name") for t in (question.get("topicTags") or []) if t.get("name")],
    }

# ----------------------------- 落盘 -----------------------------

def problem_folder(frontend_id: str, slug: str) -> str:
    return os.path.join(SOLUTIONS_DIR, f"{safe_int(frontend_id):04d}-{slug}")

def write_solution(folder: str, code: str, lang: str) -> str:
    """写出代码文件，返回相对仓库根目录的路径。"""
    ext = LANG_EXT.get(lang.lower(), ".txt")
    filename = f"solution{ext}"
    path = os.path.join(folder, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(code.rstrip("\n") + "\n")
    return path.replace(os.sep, "/")

def write_problem_readme(folder: str, meta: dict, slug: str, filename: str) -> None:
    tags = "、".join(meta["tags"]) if meta["tags"] else "无"
    lines = [
        f"# {safe_int(meta['frontend_id'])}. {meta['title']}",
        "",
        f"- 题目链接：{BASE_URL}/problems/{slug}/",
        f"- 难度：{meta['difficulty']}",
        f"- 标签：{tags}",
        f"- 代码：[{filename}](./{filename})",
        "",
    ]
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))

# ----------------------------- 标签索引 -----------------------------

def build_index(synced: dict) -> str:
    """按标签生成 Markdown 索引；同标签内 Easy < Medium < Hard，再按题号升序。"""
    # 同一题目可能在不同语言下提交过多次，按 slug 去重（保留最后同步的一条）
    problems: dict[str, dict] = {}
    for entry in synced.values():
        slug = entry.get("slug")
        if not slug:
            continue
        problems[slug] = entry

    by_tag: dict[str, list[dict]] = {}
    for entry in problems.values():
        for tag in entry.get("tags") or ["未分类"]:
            by_tag.setdefault(tag, []).append(entry)

    lines = ["## 题目标签索引", ""]
    if not by_tag:
        lines.append("_暂无已同步的题目_")
        return "\n".join(lines) + "\n"

    for tag in sorted(by_tag):
        items = sorted(
            by_tag[tag],
            key=lambda e: (
                DIFFICULTY_ORDER.get(e.get("difficulty"), 3),
                safe_int(e.get("frontend_id"), 9999),
            ),
        )
        lines.append(f"### {tag} ({len(items)})")
        lines.append("")
        lines.append("| 题目 | 难度 |")
        lines.append("| --- | --- |")
        for item in items:
            name = f"{safe_int(item.get('frontend_id'))}. {item.get('title') or item['slug']}"
            lines.append(f"| [{name}]({item.get('file')}) | {item.get('difficulty') or '-'} |")
        lines.append("")

    return "\n".join(lines)

def update_root_readme(index_md: str) -> None:
    """把索引写入根 README.md 的标记区间；标记不存在则自动补上。"""
    if os.path.exists(README_FILE):
        with open(README_FILE, encoding="utf-8") as fh:
            content = fh.read()
    else:
        content = "# LeetCode 题解仓库\n\n由 GitHub Actions 自动同步 AC 代码。\n\n"

    if TOPICS_START not in content or TOPICS_END not in content:
        content = content.rstrip() + f"\n\n{TOPICS_START}\n{TOPICS_END}\n"

    start = content.index(TOPICS_START) + len(TOPICS_START)
    end = content.index(TOPICS_END)
    new_content = content[:start] + "\n\n" + index_md.strip() + "\n\n" + content[end:]

    with open(README_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(new_content)
    log(f"{README_FILE} 标签索引已更新")

# ----------------------------- 主流程 -----------------------------

def main() -> int:
    log("===== 开始同步 AC 代码 =====")

    cfg = load_config()
    headers = build_headers(cfg)

    synced = load_synced()
    submissions, has_title_slug = fetch_recent_submissions(headers)
    title_map = {} if has_title_slug else load_title_slug_map(headers)

    pending = [
        sub
        for sub in submissions
        if (sub.get("statusDisplay") or "") in ACCEPTED_STATUS
        and str(sub.get("id")) not in synced
    ]
    log(f"待同步的 AC 记录 {len(pending)} 条")

    updated = 0
    for sub in pending[:MAX_NEW_PER_RUN]:
        submission_id = str(sub.get("id"))

        # 1. 确定 slug（优先用提交记录自带的 titleSlug）
        slug = (sub.get("titleSlug") or "").strip() if has_title_slug else ""
        if not slug:
            slug = title_map.get((sub.get("title") or "").strip().lower(), "")
        if not slug:
            log(f"[WARN] 无法确定 slug，跳过提交 {submission_id}（{sub.get('title')}）")
            continue

        # 2. 拉取代码
        detail = fetch_submission_detail(submission_id, headers)
        if not detail:
            log(f"[WARN] 拉取代码失败，跳过提交 {submission_id}（{slug}）")
            continue
        code = detail.get("code") or ""
        if not code.strip():
            log(f"[WARN] 提交 {submission_id} 代码为空，跳过")
            continue
        lang = ((detail.get("lang") or {}).get("name") or sub.get("lang") or "").strip()

        # 3. 拉取题目元信息
        meta = fetch_question_meta(slug, headers)

        # 4. 写代码文件与题目 README
        folder = problem_folder(meta["frontend_id"], slug)
        os.makedirs(folder, exist_ok=True)
        file_path = write_solution(folder, code, lang)
        write_problem_readme(folder, meta, slug, os.path.basename(file_path))

        # 5. 记录到 synced_ids.json
        synced[submission_id] = {
            "slug": slug,
            "frontend_id": meta["frontend_id"],
            "title": meta["title"],
            "difficulty": meta["difficulty"],
            "tags": meta["tags"],
            "lang": lang,
            "file": file_path,
            "synced_at": datetime.now(BEIJING_TZ).strftime("%Y-%m-%d %H:%M:%S"),
        }
        updated += 1
        log(f"已同步 {meta['frontend_id']}. {meta['title']}（{lang}）-> {file_path}")

    if updated:
        save_synced(synced)
        update_root_readme(build_index(synced))
        log(f"本次同步完成，共 {updated} 条")
    else:
        log("没有新的 AC 记录，跳过写入")

    return 0

if __name__ == "__main__":
    sys.exit(main())
