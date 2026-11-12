"""同步 LeetCode 中文站的 AC 提交记录。

流程：
1. 分页拉取 submissionList，筛出 Accepted 的提交；
2. 用 problemsetQuestionList(AC) 建立 标题 -> 题目元信息 映射，补全 titleSlug；
3. 按题目分组，只保留 submission_id 最大的一条（最新一次 AC）；
4. 拉取代码写入 solutions/{题号}-{slug}/solution.{ext}，并重建 README 标签索引。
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
MAX_PROBLEM_PAGES = 10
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

# SubmissionDumpNode 没有 titleSlug，只能拿基础字段，slug 靠题目列表映射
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

# 带登录态查询，包含付费题与数据库题，标题语言与提交列表一致
PROBLEMSET_QUERY = """
query problemsetQuestionList($categorySlug: String, $skip: Int, $limit: Int, $filters: QuestionListFilterInput) {
  problemsetQuestionList(
    categorySlug: $categorySlug
    skip: $skip
    limit: $limit
    filters: $filters
  ) {
    totalNum
    questions {
      frontendQuestionId
      titleSlug
      title
      difficulty
      topicTags {
        name
      }
    }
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

# 中文站的详情查询名称不确定，按顺序尝试
DETAIL_QUERIES = {
    "submissionDetail": """
query submissionDetail($submissionId: Int!) {
  submissionDetail(submissionId: $submissionId) {
    code
  }
}
""",
    "submissionDetails": """
query submissionDetails($submissionId: Int!) {
  submissionDetails(submissionId: $submissionId) {
    code
  }
}
""",
}
DETAIL_ORDER = ["submissionDetail", "submissionDetails"]

INTROSPECTION_QUERY = """
query IntrospectionType($name: String!) {
  __type(name: $name) {
    name
    fields {
      name
    }
  }
}
"""

_detail_field = None
_failed_detail_fields = set()
_schema_logged = False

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
        "Accept-Language": "zh-CN,zh;q=0.9",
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
                snippet = (resp.text or "").replace("\n", " ")[:400]
                raise RuntimeError(f"HTTP {resp.status_code}: {snippet}")
            data = resp.json()
        except Exception as exc:
            last_error = str(exc)
            log(f"[WARN] {operation} 第 {attempt} 次请求失败: {last_error}")
            # 400 表示查询字段非法，重试没有意义
            if last_error.startswith("HTTP 400"):
                break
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
        fail(f"{operation} 失败: {last_error}")
    log(f"[WARN] {operation} 失败，跳过: {last_error}")
    return None

def describe_type(headers: dict, type_name: str) -> list:
    data = graphql("IntrospectionType", INTROSPECTION_QUERY, {"name": type_name}, headers)
    if not data:
        return []
    type_info = data.get("__type") or {}
    return [field.get("name") for field in (type_info.get("fields") or []) if field.get("name")]

def log_submission_schema(headers: dict) -> None:
    """代码查询失败时打印真实字段名，便于一次性定位。"""
    global _schema_logged
    if _schema_logged:
        return
    _schema_logged = True

    node_fields = describe_type(headers, "SubmissionDumpNode")
    if node_fields:
        log(f"[INFO] SubmissionDumpNode 字段: {', '.join(node_fields)}")

    query_fields = describe_type(headers, "Query")
    if query_fields:
        related = [name for name in query_fields if "ubmission" in name.lower()]
        log(f"[INFO] Query 中与提交相关的字段: {', '.join(related) or '无'}")
    else:
        log("[WARN] 服务端未开放 introspection，无法列出字段")

def ensure_signed_in(headers: dict) -> None:
    data = graphql("userStatus", USER_STATUS_QUERY, {}, headers, strict=True)
    status = (data or {}).get("userStatus") or {}
    if not status.get("isSignedIn"):
        fail("Cookie 已失效，请更新 LEETCODE_SESSION / LEETCODE_CSRFTOKEN")
    log(f"登录状态正常，账号: {status.get('username') or '未知'}")

def fetch_recent_submissions(headers: dict) -> list:
    records = []

    for page in range(MAX_PAGES):
        variables = {"offset": page * PAGE_SIZE, "limit": PAGE_SIZE}
        data = graphql("submissionList", SUBMISSION_LIST_QUERY, variables, headers)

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

        time.sleep(0.3)

    return records

def fetch_ac_question_map(headers: dict) -> dict:
    """用登录态拉取已 AC 题目列表，建立 归一化标题 -> 题目元信息 映射。"""
    mapping = {}
    skip = 0
    limit = 100

    for page in range(MAX_PROBLEM_PAGES):
        variables = {
            "categorySlug": "",
            "skip": skip,
            "limit": limit,
            "filters": {"status": "AC"},
        }
        data = graphql("problemsetQuestionList", PROBLEMSET_QUERY, variables, headers)
        if data is None:
            if page == 0:
                log("[WARN] problemsetQuestionList 不可用，改用公开题目接口")
                return {}
            break

        block = data.get("problemsetQuestionList") or {}
        questions = block.get("questions") or []
        total = safe_int(block.get("totalNum"))
        if page == 0:
            log(f"已 AC 题目列表共 {total} 道")

        if not questions:
            break

        for question in questions:
            slug = (question.get("titleSlug") or "").strip()
            if not slug:
                continue
            entry = {
                "slug": slug,
                "title": (question.get("title") or "").strip(),
                "frontend_id": str(question.get("frontendQuestionId") or "").strip(),
                "difficulty": (question.get("difficulty") or "").strip(),
                "tags": [
                    tag.get("name")
                    for tag in (question.get("topicTags") or [])
                    if tag.get("name")
                ],
            }
            mapping[normalize_title(entry["title"])] = entry

        skip += len(questions)
        if total and skip >= total:
            break
        time.sleep(0.3)

    if mapping:
        log(f"题目映射加载完成（登录态），共 {len(mapping)} 道")
    return mapping

def fetch_public_question_map(headers: dict) -> dict:
    """兜底：公开题目接口，只覆盖免费题。"""
    try:
        resp = requests.get(
            PROBLEM_LIST_API,
            headers={
                "Cookie": headers["Cookie"],
                "Accept-Language": headers["Accept-Language"],
                "User-Agent": headers["User-Agent"],
                "Referer": "https://leetcode.cn/problemset/",
            },
            timeout=TIMEOUT,
        )
        resp.raise_for_status()
        payload = resp.json()
    except Exception as exc:
        log(f"[WARN] 获取公开题目列表失败: {exc}")
        return {}

    mapping = {}
    for item in payload.get("stat_status_pairs") or []:
        stat = item.get("stat") or {}
        title = stat.get("question__title")
        slug = stat.get("question__title_slug")
        if not title or not slug:
            continue
        mapping[normalize_title(title)] = {
            "slug": slug,
            "title": title,
            "frontend_id": str(stat.get("frontend_question_id") or "").strip(),
            "difficulty": "",
            "tags": [],
        }
    log(f"题目映射加载完成（公开接口），共 {len(mapping)} 道")
    return mapping

def normalize_records(raw_records, question_map: dict) -> list:
    seen = set()
    result = []
    missing = 0

    for item in raw_records:
        submission_id = str(item.get("id") or "").strip()
        if not submission_id or submission_id in seen:
            continue
        seen.add(submission_id)

        if item.get("statusDisplay") not in ACCEPTED_STATUS:
            continue

        title = (item.get("title") or "").strip()
        info = question_map.get(normalize_title(title))
        if not info:
            missing += 1
            log(f"[WARN] 提交 {submission_id}（{title}）未在题目映射中找到，跳过")
            continue

        result.append(
            {
                "id": submission_id,
                "rank": safe_int(submission_id),
                "slug": info["slug"],
                "title": info.get("title") or title,
                "lang": (item.get("lang") or "").strip(),
                "frontend_id": info.get("frontend_id") or "",
                "difficulty": info.get("difficulty") or "",
                "tags": info.get("tags") or [],
            }
        )

    if missing:
        log(f"[WARN] 共 {missing} 条 AC 提交未匹配到题目，已跳过")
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
    global _detail_field

    order = []
    if _detail_field:
        order.append(_detail_field)
    order.extend(name for name in DETAIL_ORDER if name not in order and name not in _failed_detail_fields)

    for name in order:
        data = graphql(name, DETAIL_QUERIES[name], {"submissionId": safe_int(submission_id)}, headers)
        if data is None:
            _failed_detail_fields.add(name)
            continue

        code = (data.get(name) or {}).get("code")
        if not code:
            log(f"[WARN] {name} 未返回代码（提交 {submission_id}）")
            return None

        _detail_field = name
        return code

    log_submission_schema(headers)
    return None

def fetch_question_meta(headers: dict, slug: str) -> dict:
    data = graphql("questionMeta", QUESTION_META_QUERY, {"titleSlug": slug}, headers)
    if not data:
        return {}
    question = data.get("question") or {}
    return {
        "frontend_id": str(question.get("questionFrontendId") or "").strip(),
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

def write_solution(record: dict, code: str, lang: str) -> str:
    ext = LANG_EXT.get(lang) or ".txt"
    folder = Path(SOLUTIONS_DIR) / problem_dir_name(record.get("frontend_id"), record["slug"])
    folder.mkdir(parents=True, exist_ok=True)

    target = folder / f"solution{ext}"
    target.write_text(code if code.endswith("\n") else code + "\n", encoding="utf-8")

    for leftover in folder.glob("solution.*"):
        if leftover.name != target.name:
            leftover.unlink()
            log(f"[INFO] 清理旧代码文件 {leftover}")

    return target.as_posix()

def write_problem_readme(record: dict, lang: str, solution_path: str) -> None:
    frontend_id = record.get("frontend_id") or record["slug"]
    difficulty = DIFFICULTY_CN.get(record.get("difficulty", ""), record.get("difficulty") or "未知")
    tags = record.get("tags") or []

    lines = [
        f"# {frontend_id}. {record.get('title') or record['slug']}",
        "",
        f"- 题目链接：https://leetcode.cn/problems/{record['slug']}/",
        f"- 难度：{difficulty}",
        f"- 标签：{'、'.join(tags) if tags else '无'}",
        f"- 语言：{lang or '未知'}",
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

    raw_records = fetch_recent_submissions(headers)
    log(f"共拉取到 {len(raw_records)} 条提交记录")

    question_map = fetch_ac_question_map(headers)
    if not question_map:
        question_map = fetch_public_question_map(headers)

    records = normalize_records(raw_records, question_map)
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

        if not record.get("frontend_id") or not record.get("tags"):
            meta = fetch_question_meta(headers, record["slug"])
            for key in ("frontend_id", "difficulty", "tags", "title"):
                if not record.get(key) and meta.get(key):
                    record[key] = meta[key]

        code = fetch_submission_code(headers, record["id"])
        if not code:
            continue

        solution_path = write_solution(record, code, record["lang"])
        write_problem_readme(record, record["lang"], solution_path)

        for key in [k for k, v in synced.items() if (v or {}).get("slug") == record["slug"]]:
            del synced[key]

        synced[record["id"]] = {
            "slug": record["slug"],
            "frontend_id": record.get("frontend_id") or "",
            "title": record.get("title") or "",
            "difficulty": record.get("difficulty") or "",
            "tags": record.get("tags") or [],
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
