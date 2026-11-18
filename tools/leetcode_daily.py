#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LeetCode 中文站（leetcode.cn）每日提醒 / 保底提交脚本。

通过环境变量 MODE 区分两种运行模式：
- MODE=remind  （北京时间 19:00）：今日没有 AC 记录时发送提醒邮件，不做提交；
- MODE=fallback（北京时间 22:00）：今日没有 AC 记录时自动提交一次代码：
  - daily.random_from_repo=false（默认）：向 daily.problem_slug 提交预设的两数之和代码；
  - daily.random_from_repo=true：从 problems/ 题库里随机抽一道已 AC 的题，用本地代码提交。
  提交后发送结果邮件并写入 docs/submission-log.md。

流程：
1. 读取并校验环境变量（LeetCode 凭据 + SMTP 配置 + MODE）；
2. 校验登录态（userStatus），再查本人最近提交（submissionList）判断今天是否已 AC；
3. 按 MODE 执行提醒或提交；
4. 邮件发送失败只打印错误，不影响退出码。

运行环境：Python 3.12，依赖 requests。
"""

from __future__ import annotations

import json
import os
import random
import smtplib
import sys
import time
from datetime import date, datetime
from email.header import Header
from email.mime.text import MIMEText
from zoneinfo import ZoneInfo

import requests

from config import Config

# ----------------------------- 常量配置 -----------------------------

CFG = Config.load()

BASE_URL = "https://leetcode.cn"
GRAPHQL_URL = f"{BASE_URL}/graphql/"
SUBMIT_URL = BASE_URL + "/problems/{slug}/submit/"
CHECK_URL = BASE_URL + "/submissions/detail/{submission_id}/check/"

PROBLEM_SLUG = CFG.problem_slug   # 保底提交的题目 slug
LANG = CFG.lang                   # 提交使用的语言
TIMEOUT = 30                      # 所有 HTTP 请求统一 30 秒超时
POLL_INTERVAL = CFG.poll_interval         # 判题结果轮询间隔（秒）
POLL_MAX_ATTEMPTS = CFG.poll_max_attempts  # 最多轮询次数

LOG_FILE = CFG.daily_log          # 保底提交日志（docs/submission-log.md）
LOG_HEADER = (
    "# LeetCode 每日自动提交日志\n\n"
    "| 北京时间 | 题目 | 语言 | 结果 | 提交 ID |\n"
    "| --- | --- | --- | --- | --- |\n"
)

BEIJING_TZ = ZoneInfo("Asia/Shanghai")

REQUIRED_ENV = [
    "LEETCODE_SESSION",
    "LEETCODE_CSRFTOKEN",
    "LEETCODE_USERNAME",
    "SMTP_HOST",
    "SMTP_PORT",
    "SMTP_USER",
    "SMTP_PASS",
    "MAIL_TO",
]

VALID_MODES = {"remind", "fallback"}

# 预设代码：Two Sum 的 Java 哈希表解法，稳定通过
PRESET_CODE = '''class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            if (seen.containsKey(complement)) {
                return new int[] {seen.get(complement), i};
            }
            seen.put(nums[i], i);
        }
        return new int[0];
    }
}
'''

# ----------------------------- 随机抽题 -----------------------------

def pick_repo_problem() -> dict | None:
    """从同步台账里随机挑一道已 AC 且本地存有题解代码的题目。

    返回 {slug, lang, code, title, frontend_id}；台账缺失或无可用题目时返回 None。
    """
    try:
        raw = json.loads(CFG.synced_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        log(f"[WARN] 读取同步台账失败: {exc}")
        return None

    items = raw.get("items") if isinstance(raw, dict) else None
    if not isinstance(items, dict):
        log("[WARN] 同步台账格式异常，缺少 items")
        return None

    candidates: list[dict] = []
    for item in items.values():
        if not isinstance(item, dict):
            continue
        slug = (item.get("slug") or "").strip()
        lang = (item.get("lang") or "").strip()
        dir_name = (item.get("dir") or "").strip()
        if not (slug and lang and dir_name):
            continue

        directory = CFG.solutions_dir / dir_name
        if not directory.is_dir():
            continue
        files = sorted(directory.glob("solution.*"))
        if not files:
            continue
        try:
            code = files[0].read_text(encoding="utf-8").strip()
        except OSError:
            continue
        if not code:
            continue

        candidates.append(
            {
                "slug": slug,
                "lang": lang,
                "code": code,
                "title": item.get("title") or slug,
                "frontend_id": item.get("frontend_id") or "",
            }
        )

    if not candidates:
        log("[WARN] 本地题库里没有可用的题解代码，无法随机抽题")
        return None

    picked = random.choice(candidates)
    log(
        f"从本地题库 {len(candidates)} 道题中随机抽中: "
        f"{picked['frontend_id']}. {picked['title']} ({picked['lang']})"
    )
    return picked


# ----------------------------- GraphQL 语句 -----------------------------

# 中文站没有 recentAcSubmissionList，改用本人提交列表 submissionList
RECENT_SUBMISSIONS_QUERY = """
query submissionList($offset: Int!, $limit: Int!) {
  submissionList(offset: $offset, limit: $limit) {
    hasNext
    lastKey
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

USER_STATUS_QUERY = """
query userStatus {
  userStatus {
    isSignedIn
    username
  }
}
"""

QUESTION_ID_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionId
    questionFrontendId
    titleSlug
    title
  }
}
"""

# 中文站可能返回中文状态，两种都认
ACCEPTED_STATUS = {"Accepted", "通过"}

# ----------------------------- 通用工具 -----------------------------

def log(message: str) -> None:
    """带北京时间戳的日志输出。"""
    ts = datetime.now(BEIJING_TZ).strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {message}", flush=True)

def summarize(resp: requests.Response) -> str:
    """截断响应体，用于日志和邮件摘要。"""
    text = (resp.text or "").strip().replace("\n", " ")
    return text[:300] if text else "<空响应体>"

def to_beijing_date(timestamp) -> date | None:
    """把 LeetCode 返回的秒级时间戳转换为北京时间日期。"""
    try:
        return datetime.fromtimestamp(int(timestamp), tz=BEIJING_TZ).date()
    except (TypeError, ValueError):
        return None

def write_log(status: str, slug: str, lang: str, submission_id: str = "-") -> None:
    """把保底提交结果追加到 docs/submission-log.md，供工作流提交回仓库。"""
    line = (
        f"| {datetime.now(BEIJING_TZ).strftime('%Y-%m-%d %H:%M:%S')} "
        f"| {slug} | {lang} | {status} | {submission_id or '-'} |\n"
    )
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        need_header = (not LOG_FILE.exists()) or LOG_FILE.stat().st_size == 0
        with open(LOG_FILE, "a", encoding="utf-8") as fh:
            if need_header:
                fh.write(LOG_HEADER)
            fh.write(line)
        log(f"结果已写入 {CFG.rel(LOG_FILE)}")
    except OSError as exc:
        print(f"[ERROR] 写入日志失败: {exc}", file=sys.stderr)

def repo_url() -> str:
    """仓库地址：优先 REPO_URL，其次由 GITHUB_REPOSITORY 拼接。"""
    explicit = os.environ.get("REPO_URL", "").strip()
    if explicit:
        return explicit
    repo = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if repo:
        return f"https://github.com/{repo}"
    return "https://github.com"

# ----------------------------- 配置与请求头 -----------------------------

def load_config() -> dict:
    """读取并校验所需环境变量（含 MODE）。"""
    missing = [name for name in REQUIRED_ENV if not os.environ.get(name, "").strip()]
    if missing:
        print(f"[ERROR] 缺少必需的环境变量: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)

    cfg = {name: os.environ[name].strip() for name in REQUIRED_ENV}

    try:
        cfg["SMTP_PORT"] = int(cfg["SMTP_PORT"])
    except ValueError:
        print(f"[ERROR] SMTP_PORT 必须是数字，当前值: {cfg['SMTP_PORT']!r}", file=sys.stderr)
        sys.exit(1)

    mode = os.environ.get("MODE", "remind").strip().lower()
    if mode not in VALID_MODES:
        print(f"[ERROR] MODE 只能是 remind 或 fallback，当前值: {mode!r}", file=sys.stderr)
        sys.exit(1)
    cfg["MODE"] = mode

    return cfg

def build_headers(cfg: dict) -> dict:
    """构造带登录态的请求头。"""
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

def graphql_post(payload: dict, headers: dict) -> dict:
    """向 GraphQL 端点发请求；网络/HTTP/GraphQL 错误都直接非零退出。"""
    log(f"POST {GRAPHQL_URL} (operation={payload.get('operationName', 'unknown')})")
    try:
        resp = requests.post(GRAPHQL_URL, json=payload, headers=headers, timeout=TIMEOUT)
    except requests.RequestException as exc:
        print(f"[ERROR] GraphQL 请求异常: {exc}", file=sys.stderr)
        sys.exit(1)

    if resp.status_code != 200:
        print(f"[ERROR] GraphQL 返回 HTTP {resp.status_code}: {summarize(resp)}", file=sys.stderr)
        sys.exit(1)

    try:
        body = resp.json()
    except ValueError:
        print(f"[ERROR] GraphQL 响应不是合法 JSON: {summarize(resp)}", file=sys.stderr)
        sys.exit(1)

    if body.get("errors"):
        print("[ERROR] GraphQL 响应包含 errors:", file=sys.stderr)
        print(json.dumps(body["errors"], ensure_ascii=False, indent=2), file=sys.stderr)
        sys.exit(1)

    return body.get("data") or {}

# ----------------------------- 登录态与今日提交检查 -----------------------------

def ensure_signed_in(headers: dict) -> None:
    """确认 Cookie 有效，避免把“未登录”误判成“今天没提交”。"""
    data = graphql_post(
        {"operationName": "userStatus", "query": USER_STATUS_QUERY, "variables": {}},
        headers,
    )
    status = data.get("userStatus") or {}
    if not status.get("isSignedIn"):
        print(
            "[ERROR] Cookie 无效（userStatus.isSignedIn = false），请重新抓取 LEETCODE_SESSION",
            file=sys.stderr,
        )
        sys.exit(1)
    log(f"登录状态校验通过，当前账号: {status.get('username')}")

def get_today_submissions(cfg: dict, headers: dict) -> list[dict]:
    """返回北京时间“今天”的 AC 提交记录。"""
    data = graphql_post(
        {
            "operationName": "submissionList",
            "query": RECENT_SUBMISSIONS_QUERY,
            "variables": {"offset": 0, "limit": 20},
        },
        headers,
    )

    container = data.get("submissionList") or {}
    records = container.get("submissions") or []
    today = datetime.now(BEIJING_TZ).date()

    todays = [
        r
        for r in records
        if to_beijing_date(r.get("timestamp")) == today
        and (r.get("statusDisplay") or "") in ACCEPTED_STATUS
    ]
    log(
        f"账号 {cfg['LEETCODE_USERNAME']} 最近 {len(records)} 条提交，"
        f"其中北京时间 {today} 的 AC 记录 {len(todays)} 条"
    )
    return todays

# ----------------------------- 代码提交（仅 fallback 模式） -----------------------------

def fetch_question_id(slug: str, headers: dict) -> int:
    """通过 GraphQL 取题目的内部 questionId。"""
    data = graphql_post(
        {
            "operationName": "questionData",
            "query": QUESTION_ID_QUERY,
            "variables": {"titleSlug": slug},
        },
        headers,
    )

    question = data.get("question") or {}
    question_id = question.get("questionId")
    if not question_id:
        print(f"[ERROR] 未能获取题目 {slug} 的 questionId", file=sys.stderr)
        sys.exit(1)

    log(f"题目 {slug} 对应内部 ID: {question_id}")
    return int(question_id)

def wait_for_result(submission_id: str, slug: str, headers: dict) -> dict:
    """轮询判题接口，直到拿到最终状态或超时。"""
    url = CHECK_URL.format(submission_id=submission_id)
    check_headers = dict(headers)
    check_headers["Referer"] = f"{BASE_URL}/problems/{slug}/"

    for attempt in range(1, POLL_MAX_ATTEMPTS + 1):
        time.sleep(POLL_INTERVAL)
        try:
            resp = requests.get(url, headers=check_headers, timeout=TIMEOUT)
            detail = resp.json()
        except (requests.RequestException, ValueError) as exc:
            log(f"第 {attempt} 次轮询失败: {exc}")
            continue

        state = detail.get("state")
        if state == "SUCCESS":
            status = detail.get("status_msg") or detail.get("status_memory") or "未知状态"
            log(f"判题完成，状态: {status}")
            return {"status": status, "detail": detail}

        log(f"第 {attempt} 次轮询，当前状态: {state}")

    log("轮询次数用尽，仍未拿到最终判题状态")
    return {"status": "判题超时(未获取到最终状态)", "detail": {}}

def submit_code(headers: dict, slug: str, lang: str, code: str) -> dict:
    """提交代码并返回结果字典。

    返回字段：
        submitted        是否成功发起提交（拿到 submission_id）
        status           可读状态（Accepted / Wrong Answer / 提交请求失败(...) 等）
        submission_id    提交 ID（可能没有）
        http_status      提交接口的 HTTP 状态码（仅失败时）
        response_summary 提交接口响应摘要（仅失败时）
    """
    question_id = fetch_question_id(slug, headers)

    submit_url = SUBMIT_URL.format(slug=slug)
    submit_headers = dict(headers)
    submit_headers["Referer"] = f"{BASE_URL}/problems/{slug}/"
    payload = {"lang": lang, "question_id": question_id, "typed_code": code}

    log(f"POST {submit_url} (lang={lang}, question_id={question_id})")
    try:
        resp = requests.post(submit_url, json=payload, headers=submit_headers, timeout=TIMEOUT)
    except requests.RequestException as exc:
        log(f"提交请求异常: {exc}")
        return {
            "submitted": False,
            "status": "提交请求异常",
            "http_status": None,
            "response_summary": str(exc),
        }

    if resp.status_code != 200:
        summary = summarize(resp)
        log(f"提交请求失败: HTTP {resp.status_code} - {summary}")
        return {
            "submitted": False,
            "status": f"提交请求失败(HTTP {resp.status_code})",
            "http_status": resp.status_code,
            "response_summary": summary,
        }

    try:
        body = resp.json()
    except ValueError:
        summary = summarize(resp)
        log(f"提交响应不是合法 JSON: {summary}")
        return {
            "submitted": False,
            "status": "提交请求失败(响应解析异常)",
            "http_status": resp.status_code,
            "response_summary": summary,
        }

    submission_id = body.get("submission_id")
    if not submission_id:
        summary = summarize(resp)
        log(f"提交响应缺少 submission_id: {summary}")
        return {
            "submitted": False,
            "status": "提交请求失败(无 submission_id)",
            "http_status": resp.status_code,
            "response_summary": summary,
        }

    log(f"提交已受理，submission_id={submission_id}，开始轮询判题结果")
    result = wait_for_result(str(submission_id), slug, headers)
    return {
        "submitted": True,
        "submission_id": submission_id,
        "status": result["status"],
    }

# ----------------------------- 邮件通知 -----------------------------

def send_email(cfg: dict, subject: str, lines: list[str]) -> bool:
    """发送纯文本邮件；失败只打印错误，不影响调用方的退出码。"""
    body = "\n".join(lines)

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = Header(subject, "utf-8")
    msg["From"] = cfg["SMTP_USER"]
    msg["To"] = cfg["MAIL_TO"]

    try:
        with smtplib.SMTP_SSL(cfg["SMTP_HOST"], cfg["SMTP_PORT"], timeout=TIMEOUT) as server:
            server.login(cfg["SMTP_USER"], cfg["SMTP_PASS"])
            server.send_message(msg)
        log(f"邮件已发送至 {cfg['MAIL_TO']}")
        return True
    except Exception as exc:  # noqa: BLE001 - 邮件失败不掩盖业务结果
        print(f"[ERROR] 邮件发送失败: {exc}", file=sys.stderr)
        return False

# ----------------------------- 主流程 -----------------------------

def run_remind(cfg: dict, todays: list[dict]) -> int:
    """提醒模式：只在今天没有 AC 时发提醒邮件。"""
    if todays:
        log("今日已提交，无需提醒")
        return 0

    today = datetime.now(BEIJING_TZ).strftime("%Y-%m-%d")
    log("今日暂无提交，发送提醒邮件")
    lines = [
        f"北京时间：{datetime.now(BEIJING_TZ).strftime('%Y-%m-%d %H:%M:%S')} (Asia/Shanghai)",
        f"今天（{today}）还没有检测到 LeetCode 的 AC 记录。",
        "如果已经在力扣提交过，可能是未通过或尚未同步，请到力扣确认。",
        f"仓库地址：{repo_url()}",
    ]
    send_email(cfg, f"[LeetCode每日提醒] 今天还没提交 - {today}", lines)
    return 0

def run_fallback(cfg: dict, headers: dict, todays: list[dict]) -> int:
    """保底模式：今天没有 AC 时提交一次代码并通知结果。

    daily.random_from_repo=true 时从本地题库随机抽题，否则提交固定题目的预设代码。
    """
    if todays:
        log("今日已提交，跳过自动提交")
        return 0

    target = pick_repo_problem() if CFG.random_from_repo else None
    if target is None:
        if CFG.random_from_repo:
            log(f"[WARN] 随机抽题失败，退回固定题目 {PROBLEM_SLUG}")
        target = {
            "slug": PROBLEM_SLUG,
            "lang": LANG,
            "code": PRESET_CODE,
            "title": PROBLEM_SLUG,
            "frontend_id": "",
        }

    slug = target["slug"]
    lang = target["lang"]
    log(f"今日暂无提交，开始向 {slug} 提交 {lang} 代码")
    result = submit_code(headers, slug, lang, target["code"])

    status = result.get("status") or "未知状态"
    accepted = bool(result.get("submitted")) and status == "Accepted"

    write_log(status, slug, lang, result.get("submission_id", "-"))

    today = datetime.now(BEIJING_TZ).strftime("%Y-%m-%d")
    title = f"{target['frontend_id']}. {target['title']}" if target["frontend_id"] else target["title"]
    lines = [
        f"北京时间：{datetime.now(BEIJING_TZ).strftime('%Y-%m-%d %H:%M:%S')} (Asia/Shanghai)",
        f"题目：{title} ({slug})",
        f"语言：{lang}",
        f"提交结果：{status}",
    ]
    if result.get("submission_id"):
        lines.append(f"提交 ID：{result['submission_id']}")
    if result.get("http_status") is not None:
        lines.append(f"HTTP 状态码：{result['http_status']}")
    if result.get("response_summary"):
        lines.append(f"响应摘要：{result['response_summary']}")

    send_email(cfg, f"[LeetCode自动提交] {status} - {today}", lines)

    if accepted:
        log("自动提交完成，结果 Accepted")
        return 0

    log(f"自动提交结束，但结果不是 Accepted：{status}")
    return 1

def main() -> int:
    log("===== LeetCode 每日任务开始 =====")

    cfg = load_config()
    headers = build_headers(cfg)
    log(f"运行模式: {cfg['MODE']}")
    log(f"当前北京时间: {datetime.now(BEIJING_TZ).strftime('%Y-%m-%d %H:%M:%S')}")

    # 0. 先确认 Cookie 有效
    ensure_signed_in(headers)

    # 1. 判断今天是否已有 AC 记录
    todays = get_today_submissions(cfg, headers)

    # 2. 按模式分流
    if cfg["MODE"] == "remind":
        return run_remind(cfg, todays)
    return run_fallback(cfg, headers, todays)

if __name__ == "__main__":
    sys.exit(main())
