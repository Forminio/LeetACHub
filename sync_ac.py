"""同步 LeetCode 中文站的 AC 提交记录。

流程：
1. 分页拉取 submissionList，筛出 Accepted 的提交；
2. 按题目（titleSlug）分组，只保留 submission_id 最大的一条，即最新一次 AC；
3. 拉取该次提交的代码，写入 solutions/{题号}-{slug}/solution.{ext}；
4. 更新 synced_ids.json（一题一条）并重建 README 的标签索引。
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

GRAPHQL_URL = "https://leetcode.cn/graphql/"
PROBLEM_LIST_API = "https://leetcode.cn/api/problems/all/"

TIMEOUT = 30
PAGE_SIZE = 20
MAX_PAGES = 10
MAX_NEW_PER_RUN = 50
RETRY_TIMES = 3
RETRY_DELAY = 1.0

SYNCED_FILE = "synced_ids.json"
SOLUTIONS_DIR = "solutions"
README_FILE = "README.md"

TOPICS_START = "<!-- LEETCODE_TOPICS_START -->"
TOPICS_END = "<!-- LEETCODE_TOPICS_END -->"

ACCEPTED_STATUS = {"Accepted", "通过"}

DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
DIFFICULTY_CN = {"Easy": "简单", "Medium": "中等", "Hard": "困难"}

LANG_EXT = {
    "python3": ".py",
    "python": ".py",
    "java": ".java",
    "cpp": ".cpp",
    "c": ".c",
    "csharp": ".cs",
    "golang": ".go",
    "javascript": ".js",
    "typescript": ".ts",
    "rust": ".rs",
    "kotlin": ".kt",
    "swift": ".swift",
    "scala": ".scala",
    "ruby": ".rb",
    "php": ".php",
    "mysql": ".sql",
    "mssql": ".sql",
    "oraclesql": ".sql",
    "bash": ".sh",
    "dart": ".dart",
    "elixir": ".ex",
    "racket": ".rkt",
    "erlang": ".erl",
}

README_HEADER = (
    "# LeetCode 题解\n\n"
    "本仓库由 GitHub Actions 自动同步 LeetCode 中文站的 AC 提交记录，"
    "并自动生成按标签分类的索引。\n\n"
    "同一道题多次提交时，只保留最新一次 AC 的代码。\n"
)

USER_STATUS_QUERY = """
query userStatus {
  userStatus {
    isSignedIn
    username
  }
}
"""

# 只查询确定存在的字段：不带 timestamp / lastKey，避免整条查询被服务端判为非法
SUBMISSION_LIST_QUERY = """
query submissionList($offset: Int!, $limit: Int!) {
  submissionList(offset: $offset, limit: $limit) {
    hasNext
    submissions {
      id
      title
      titleSlug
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
      statusDisplay
      lang
    }
  }
}
"""

# 只取 code，语言直接用提交列表里的 lang，避免 lang { verboseName } 这类不确定字段
SUBMISSION_DETAIL_QUERY = """
query submissionDetails($submissionId: Int!) {
  submissionDetails(submissionId: $submissionId) {
    code
  }
}
"""

QUESTION_META_QUERY = """
query questionMeta($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionId
    questionFrontendId
    titleSlug
    title
    difficulty
    topicTags {
      name
    }
  }
}
"""

def log(message: str) -> None:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    print(f"[{now}] {message}", flush=True)

def fail(message: str) -> None:
    log(f"[ERROR] {message}")
    sys.exit(1)

def safe_int(value) -> int:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return 0

def normalize_title(text: str) -> str:
    """去掉题号前缀和空白，统一用于标题匹配。"""
    title = (text or "").strip()
    title = re.sub(r"^\d+\s*[.、]\s*", "", title)
    title = re.sub(r"\s+", "", title)
    return title.lower()

def load_config() -> dict:
    cfg = {
        "SESSION": os.environ.get("LEETCODE_SESSION", "").strip(),
        "CSRF": os.environ.get("LEETCODE_CSRFTOKEN", "").strip(),
        "USERNAME": os.environ.get("LEETCODE_USERNAME", "").strip(),
    }
    missing = [key for key, value in cfg.items() if not value and key != "USERNAME"]
    if missing:
        fail(f"缺少必要的环境变量/Secrets: {', '.join('LEETCODE_' + k for k in missing)}")
    return cfg

def build_headers(cfg: dict) -> dict:
    return {
        "Cookie": f"LEETCODE_SESSION={cfg['SESSION']}; csrftoken={cfg['CSRF']}",
        "x-csrftoken": cfg["CSRF"],
        "Content-Type": "application/json",
        "Referer": "https://leetcode.cn/",
        "Origin": "https://leetcode.cn",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        ),
    }

def graphql(operation: str, query: str, variables: dict, headers: dict, strict: bool = False):
    """执行 GraphQL 请求。strict=True 时失败直接退出，否则返回 None 交给调用方降级。"""
    payload = {"operationName": operation, "query": query, "variables": variables}
    last_error = ""

    for attempt in range(1, RETRY_TIMES + 1):
        try:
            resp = requests.post(GRAPHQL_URL, json=payload, headers=headers, timeout=TIMEOUT)
            if resp.status_code != 200:
                # 把响应体打出来，否则只能看到 Bad Request，无法定位是哪个字段非法
                snippet = (resp.text or "").replace("\n", " ")[:600]
                raise RuntimeError(f"HTTP {resp.status_code}: {snippet}")
            data = resp.json()
        except Exception as exc:
            last_error = str(exc)
            log(f"[WARN] {operation} 第 {attempt} 次请求失败: {last_error}")
            if attempt < RETRY_TIMES:
                time.sleep(RETRY_DELAY)
            continue

        if data.get("errors"):
            detail = "; ".join(str(err.get("message")) for err in data["errors"])
            if not strict:
                log(f"[WARN] {operation} 返回错误，走降级逻辑: {detail}")
                return None
            fail(f"{operation} 返回错误: {detail}")

        return data.get("data") or {}

    if strict:
        fail(f"{operation} 连续 {RETRY_TIMES} 次失败: {last_error}")
    log(f"[WARN] {operation} 连续 {RETRY_TIMES} 次失败，跳过: {last_error}")
    return None

def ensure_signed_in(headers: dict) -> None:
    data = graphql("userStatus", USER_STATUS_QUERY, {}, headers, strict=True)
    status = (data or {}).get("userStatus") or {}
    if not status.get("isSignedIn"):
        fail("Cookie 已失效，请更新 LEETCODE_SESSION / LEETCODE_CSRFTOKEN")
    log(f"登录状态正常，账号: {status.get('username') or '未知'}")

def fetch_recent_submissions(headers: dict):
    """分页拉取提交记录，返回 (原始记录列表, 是否支持 titleSlug)。"""
    records = []
    has_title_slug = True

    for page in range(MAX_PAGES):
        variables = {"offset": page * PAGE_SIZE, "limit": PAGE_SIZE}

        data = None
        if has_title_slug:
            data = graphql("submissionList", SUBMISSION_LIST_QUERY, variables, headers)
            if data is None:
                log("[WARN] submissionList 不支持 titleSlug 字段，切换为基础字段 + 标题映射")
                has_title_slug = False

        if data is None:
            data = graphql("submissionList", SUBMISSION_LIST_BASIC_QUERY, variables, headers)

        if data is None:
            if page == 0:
                fail("submissionList 查询失败，无法获取任何提交记录")
            log(f"[WARN] 第 {page + 1} 页拉取失败，使用已获取的数据继续")
            break

        block = data.get("submissionList") or {}
        submissions = block.get("submissions") or []
        if not submissions:
            log(f"第 {page + 1} 页没有更多提交，停止翻页")
            break

        records.extend(submissions)
        log(f"第 {page + 1} 页获取 {len(submissions)} 条提交")

        if not block.get("hasNext"):
            break

        time.sleep(0.5)

    return records, has_title_slug

def load_title_slug_map() -> dict:
    """提交记录缺少 titleSlug 时，用题目列表接口建立 归一化标题 -> slug 映射。"""
    try:
        resp = requests.get(PROBLEM_LIST_API, timeout=TIMEOUT)
        resp.raise_for_status()
        payload = resp.json()
    except Exception as exc:
        log(f"[WARN] 获取题目列表失败: {exc}")
        return {}

    mapping = {}
    for item in payload.get("stat_status_pairs") or []:
        stat = item.get("stat") or {}
        title = stat.get("question__title")
        slug = stat.get("question__title_slug")
        if title and slug:
            mapping[normalize_title(title)] = slug
    log(f"题目标题映射加载完成，共 {len(mapping)} 条")
    return mapping

def normalize_records(raw_records, title_slug_map) -> list:
    """去重、过滤非 AC、补全 slug。"""
    seen = set()
    result = []
    missing_slug = 0

    for item in raw_records:
        submission_id = str(item.get("id") or "").strip()
        if not submission_id or submission_id in seen:
            continue
        seen.add(submission_id)

        if item.get("statusDisplay") not in ACCEPTED_STATUS:
            continue

        title = (item.get("title") or "").strip()
        slug = (item.get("titleSlug") or "").strip()
        if not slug:
            slug = title_slug_map.get(normalize_title(title), "")
        if not slug:
            missing_slug += 1
            log(f"[WARN] 提交 {submission_id}（{title}）无法确定 titleSlug，跳过")
            continue

        result.append(
            {
                "id": submission_id,
                "rank": safe_int(submission_id),
                "slug": slug,
                "title": title,
                "lang": (item.get("lang") or "").strip(),
            }
        )

    if missing_slug:
        log(f"[WARN] 共 {missing_slug} 条 AC 提交因无法匹配 titleSlug 被跳过")
    return result

def pick_latest(records) -> list:
    """每组题目只保留 submission_id 最大的一条；提交 ID 全局递增，即最新一次 AC。"""
    latest = {}
    for record in records:
        slug = record["slug"]
        current = latest.get(slug)
        if current is None or record["rank"] > current["rank"]:
            latest[slug] = record
    return sorted(latest.values(), key=lambda item: item["rank"], reverse=True)

def load_synced() -> dict:
    path = Path(SYNCED_FILE)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        log(f"[WARN] 读取 {SYNCED_FILE} 失败，按空记录处理: {exc}")
        return {}
    if not isinstance(data, dict):
        log(f"[WARN] {SYNCED_FILE} 格式异常，按空记录处理")
        return {}
    return data

def save_synced(synced: dict) -> None:
    Path(SYNCED_FILE).write_text(
        json.dumps(synced, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

def synced_rank_by_slug(synced: dict) -> dict:
    ranks = {}
    for submission_id, entry in synced.items():
        slug = (entry or {}).get("slug")
        if not slug:
            continue
        ranks[slug] = max(ranks.get(slug, 0), safe_int(submission_id))
    return ranks

def fetch_submission_code(headers: dict, submission_id: str):
    data = graphql(
        "submissionDetails",
        SUBMISSION_DETAIL_QUERY,
        {"submissionId": safe_int(submission_id)},
        headers,
    )
    if data is None:
        return None

    code = (data.get("submissionDetails") or {}).get("code")
    if not code:
        log(f"[WARN] 提交 {submission_id} 未取到代码，本次跳过，下次运行会重试")
        return None
    return code

def fetch_question_meta(headers: dict, slug: str) -> dict:
    data = graphql("questionMeta", QUESTION_META_QUERY, {"titleSlug": slug}, headers)
    if not data:
        return {}
    question = data.get("question") or {}
    return {
        "frontend_id": (str(question.get("questionFrontendId") or "")).strip(),
        "title": (question.get("title") or "").strip(),
        "difficulty": (question.get("difficulty") or "").strip(),
        "tags": [tag.get("name") for tag in (question.get("topicTags") or []) if tag.get("name")],
    }

def problem_dir_name(frontend_id: str, slug: str) -> str:
    fid = str(frontend_id or "").strip()
    if fid.isdigit():
        prefix = fid.zfill(4)
    else:
        prefix = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", fid).strip("-").lower()
    return f"{prefix}-{slug}" if prefix else slug

def write_solution(record: dict, code: str, lang: str, meta: dict) -> str:
    ext = LANG_EXT.get(lang) or LANG_EXT.get(record["lang"]) or ".txt"
    folder = Path(SOLUTIONS_DIR) / problem_dir_name(meta.get("frontend_id"), record["slug"])
    folder.mkdir(parents=True, exist_ok=True)

    target = folder / f"solution{ext}"
    target.write_text(code if code.endswith("\n") else code + "\n", encoding="utf-8")

    # 清理历史残留的其他语言代码，避免同一题目存在多份实现
    for leftover in folder.glob("solution.*"):
        if leftover.name != target.name:
            leftover.unlink()
            log(f"[INFO] 清理旧代码文件 {leftover}")

    return target.as_posix()

def write_problem_readme(record: dict, lang: str, meta: dict, solution_path: str) -> None:
    frontend_id = meta.get("frontend_id") or record["slug"]
    difficulty = DIFFICULTY_CN.get(meta.get("difficulty", ""), meta.get("difficulty") or "未知")
    tags = meta.get("tags") or []

    lines = [
        f"# {frontend_id}. {meta.get('title') or record['title']}",
        "",
        f"- 题目链接：https://leetcode.cn/problems/{record['slug']}/",
        f"- 难度：{difficulty}",
        f"- 标签：{'、'.join(tags) if tags else '无'}",
        f"- 语言：{lang or record['lang'] or '未知'}",
        f"- 代码文件：{Path(solution_path).name}",
        "",
        "本目录由 GitHub Actions 自动同步，仅保留该题最新一次 AC 的代码。",
        "",
    ]

    folder = Path(solution_path).parent
    (folder / "README.md").write_text("\n".join(lines), encoding="utf-8")

def build_index(synced: dict) -> str:
    latest = {}
    for submission_id, entry in synced.items():
        slug = (entry or {}).get("slug")
        if not slug:
            continue
        rank = safe_int(submission_id)
        if slug not in latest or rank > latest[slug][0]:
            latest[slug] = (rank, entry)

    tag_map = {}
    for entry in (item[1] for item in latest.values()):
        for tag in entry.get("tags") or ["未分类"]:
            tag_map.setdefault(tag, []).append(entry)

    def sort_key(entry: dict):
        return (
            DIFFICULTY_ORDER.get(entry.get("difficulty"), 3),
            safe_int(entry.get("frontend_id")),
            str(entry.get("frontend_id") or ""),
        )

    lines = [
        f"共收录 **{len(latest)}** 道 AC 题目，按标签分类，每题仅保留最新一次 AC 的代码。",
        "",
    ]

    for tag in sorted(tag_map):
        entries = sorted(tag_map[tag], key=sort_key)
        lines.append(f"### {tag} ({len(entries)})")
        lines.append("")
        lines.append("| 题目 | 难度 | 语言 | 代码 |")
        lines.append("| --- | --- | --- | --- |")
        for entry in entries:
            frontend_id = entry.get("frontend_id") or ""
            title = entry.get("title") or entry.get("slug")
            link = f"https://leetcode.cn/problems/{entry.get('slug')}/"
            difficulty = DIFFICULTY_CN.get(entry.get("difficulty", ""), entry.get("difficulty") or "-")
            code_link = entry.get("file") or ""
            lines.append(
                f"| [{frontend_id}. {title}]({link}) | {difficulty} | "
                f"{entry.get('lang') or '-'} | [{Path(code_link).name}]({code_link}) |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"

def locate_readme() -> Path:
    """兼容仓库里已有的小写 readme.md，避免在 Linux 上生成第二个文件。"""
    for candidate in Path(".").iterdir():
        if candidate.is_file() and candidate.name.lower() == "readme.md":
            return candidate
    return Path(README_FILE)

def update_root_readme(index_md: str) -> None:
    path = locate_readme()
    content = path.read_text(encoding="utf-8") if path.exists() else README_HEADER

    if TOPICS_START in content and TOPICS_END in content:
        head = content.split(TOPICS_START, 1)[0]
        tail = content.split(TOPICS_END, 1)[1]
        content = f"{head}{TOPICS_START}\n{index_md}{TOPICS_END}{tail}"
    else:
        content = f"{content.rstrip()}\n\n{TOPICS_START}\n{index_md}{TOPICS_END}\n"

    path.write_text(content, encoding="utf-8")

def rebuild_readme(synced: dict) -> None:
    update_root_readme(build_index(synced))

def main() -> int:
    cfg = load_config()
    headers = build_headers(cfg)
    ensure_signed_in(headers)

    raw_records, has_title_slug = fetch_recent_submissions(headers)
    log(f"共拉取到 {len(raw_records)} 条提交记录")
    title_slug_map = {} if has_title_slug else load_title_slug_map()
    records = normalize_records(raw_records, title_slug_map)
    log(f"共解析到 {len(records)} 条 AC 提交")

    synced = load_synced()
    synced_ranks = synced_rank_by_slug(synced)

    pending = [item for item in records if str(item["id"]) not in synced]
    candidates = []
    for record in pick_latest(pending):
        if synced_ranks.get(record["slug"], 0) >= record["rank"]:
            log(f"[SKIP] {record['slug']} 仓库中已有更新的 AC 记录，保持不动")
            continue
        candidates.append(record)

    if not candidates:
        log("没有需要同步的新 AC 记录")
        rebuild_readme(synced)
        return 0

    if len(candidates) > MAX_NEW_PER_RUN:
        log(f"[INFO] 本次待同步 {len(candidates)} 道，按上限只处理最新 {MAX_NEW_PER_RUN} 道")
        candidates = candidates[:MAX_NEW_PER_RUN]

    succeeded = 0

    for index, record in enumerate(candidates, 1):
        log(f"[{index}/{len(candidates)}] 同步 {record['slug']}（提交 {record['id']}）")

        code = fetch_submission_code(headers, record["id"])
        if not code:
            continue

        meta = fetch_question_meta(headers, record["slug"])
        solution_path = write_solution(record, code, record["lang"], meta)
        write_problem_readme(record, record["lang"], meta, solution_path)

        for key in [k for k, v in synced.items() if (v or {}).get("slug") == record["slug"]]:
            del synced[key]

        synced[record["id"]] = {
            "slug": record["slug"],
            "frontend_id": meta.get("frontend_id") or "",
            "title": meta.get("title") or record["title"],
            "difficulty": meta.get("difficulty") or "",
            "tags": meta.get("tags") or [],
            "lang": record["lang"],
            "file": solution_path,
            "synced_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        }
        save_synced(synced)
        rebuild_readme(synced)
        succeeded += 1

    log(f"同步完成：成功 {succeeded} 道，失败跳过 {len(candidates) - succeeded} 道")
    return 0

if __name__ == "__main__":
    sys.exit(main())
