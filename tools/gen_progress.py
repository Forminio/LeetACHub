"""读取同步台账，生成 README 顶部的 SVG 概览图（纯静态，GitHub 可直接渲染）。"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

from config import Config

WIDTH = 880
HEIGHT = 184

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

COLOR_BG = "#0d1117"
COLOR_BORDER = "#30363d"
COLOR_TITLE = "#e6edf3"
COLOR_MUTED = "#8b949e"
COLOR_FAINT = "#6e7681"
COLOR_TRACK = "#e0e0e0"
COLOR_EASY = "#00B8A3"
COLOR_MEDIUM = "#FFC01E"
COLOR_HARD = "#FF375F"

BAR_H = 12
BAR_R = BAR_H / 2


def load_stats(cfg: Config, ac_total: int = 0) -> dict:
    """从 synced_ids.json 汇总：已同步数、题库 AC 总数、各难度数量。"""
    raw: dict = {}
    if cfg.synced_file.exists():
        try:
            raw = json.loads(cfg.synced_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = {}

    items = raw.get("items") if isinstance(raw, dict) else None
    if not isinstance(items, dict):
        items = raw if isinstance(raw, dict) else {}

    counts = {"Easy": 0, "Medium": 0, "Hard": 0}
    other = 0
    for item in items.values():
        if not isinstance(item, dict):
            continue
        key = item.get("difficulty") or ""
        if key in counts:
            counts[key] += 1
        else:
            other += 1

    synced = len(items)
    total = (
        ac_total
        or int(raw.get("ac_total") or 0)
        or cfg.progress_ac_total
        or (synced + other)
    )
    return {
        "synced": synced,
        "total": max(total, synced),
        "easy": counts["Easy"],
        "medium": counts["Medium"],
        "hard": counts["Hard"],
        "other": other,
        "updated": raw.get("updated_at") or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def build_svg(stats: dict) -> str:
    total = max(int(stats["total"]), 1)
    synced = int(stats["synced"])
    easy, medium, hard = stats["easy"], stats["medium"], stats["hard"]
    percent = min(synced / total, 1.0) * 100

    left = 32
    inner_w = WIDTH - left * 2
    bar_y = 86

    # 三段难度按占题库总数的比例从左到右拼接，剩余未同步的部分用浅灰补满
    bands = [
        (COLOR_EASY, easy, 1),
        (COLOR_MEDIUM, medium, 1),
        (COLOR_HARD, hard, 1),
        (COLOR_TRACK, max(total - easy - medium - hard, 0), 0.3),
    ]
    x = float(left)
    bars = ""
    for color, value, opacity in bands:
        w = inner_w * value / total
        if w <= 0:
            continue
        bars += (
            f'  <rect x="{x:.2f}" y="{bar_y}" width="{w:.2f}" height="{BAR_H}" '
            f'fill="{color}" fill-opacity="{opacity}"/>\n'
        )
        x += w

    legend_items = [
        (COLOR_EASY, "简单", easy, left),
        (COLOR_MEDIUM, "中等", medium, left + 100),
        (COLOR_HARD, "困难", hard, left + 200),
    ]
    legend = ""
    for idx, (color, label, value, lx) in enumerate(legend_items):
        if idx:
            legend += (
                f'  <text x="{lx - 18}" y="131" font-family="{FONT}" font-size="13" '
                f'fill="{COLOR_FAINT}">|</text>\n'
            )
        legend += (
            f'  <rect x="{lx}" y="122" width="8" height="8" rx="2" fill="{color}"/>\n'
            f'  <text x="{lx + 14}" y="131" font-family="{FONT}" font-size="13" '
            f'fill="{COLOR_MUTED}">{label} <tspan font-weight="600" '
            f'fill="{COLOR_TITLE}">{value}</tspan></text>\n'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="LeetCode 同步进度 {synced}/{total}">
  <title>LeetCode 同步进度 {percent:.1f}%（{synced}/{total}）</title>
  <defs>
    <clipPath id="bar">
      <rect x="{left}" y="{bar_y}" width="{inner_w}" height="{BAR_H}" rx="{BAR_R}"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="16" fill="{COLOR_BG}" stroke="{COLOR_BORDER}"/>
  <text x="{left}" y="64" font-family="{FONT}" font-size="40" font-weight="700" fill="{COLOR_TITLE}">{percent:.1f}%</text>
  <text x="{WIDTH - left}" y="64" text-anchor="end" font-family="{FONT}" font-size="16" fill="{COLOR_MUTED}">{synced} / {total}</text>
  <rect x="{left}" y="{bar_y}" width="{inner_w}" height="{BAR_H}" rx="{BAR_R}" fill="{COLOR_TRACK}" fill-opacity="0.12"/>
  <g clip-path="url(#bar)">
{bars}  </g>
{legend}  <text x="{left}" y="160" font-family="{FONT}" font-size="11" fill="{COLOR_FAINT}">最近更新 {stats['updated']}</text>
  <text x="{WIDTH - left}" y="160" text-anchor="end" font-family="{FONT}" font-size="11" fill="{COLOR_FAINT}">LeetACHub</text>
</svg>
"""


def generate(cfg: Config, ac_total: int = 0) -> Path:
    stats = load_stats(cfg, ac_total)
    cfg.progress_svg.parent.mkdir(parents=True, exist_ok=True)
    cfg.progress_svg.write_text(build_svg(stats), encoding="utf-8")
    return cfg.progress_svg


def main() -> int:
    cfg = Config.load()
    path = generate(cfg)
    stats = load_stats(cfg)
    print(f"已生成 {cfg.rel(path)}：{stats['synced']} / {stats['total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
