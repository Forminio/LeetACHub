"""读取同步台账，生成 README 顶部的 SVG 进度条（纯静态，GitHub 可直接渲染）。"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

from config import Config

WIDTH = 880
HEIGHT = 204

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

COLOR_BG = "#0d1117"
COLOR_BORDER = "#30363d"
COLOR_TITLE = "#e6edf3"
COLOR_MUTED = "#8b949e"
COLOR_FAINT = "#6e7681"
COLOR_TRACK = "#21262d"
COLOR_EASY = "#3fb950"
COLOR_MEDIUM = "#d29922"
COLOR_HARD = "#f85149"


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
    ratio = min(synced / total, 1.0)
    percent = ratio * 100

    left = 32
    width = WIDTH - 64

    track_y, track_h = 94, 14
    fill_w = width * ratio
    knob_x = left + fill_w

    easy, medium, hard = stats["easy"], stats["medium"], stats["hard"]
    known = easy + medium + hard
    gap = 3
    dist_y, dist_h = 136, 8
    usable = width - gap * 2

    def seg(value: int) -> float:
        return 0.0 if known == 0 else usable * value / known

    easy_w, medium_w, hard_w = seg(easy), seg(medium), seg(hard)
    easy_x = left
    medium_x = easy_x + easy_w + gap
    hard_x = medium_x + medium_w + gap

    knob = ""
    if ratio > 0:
        knob = (
            f'<circle cx="{knob_x:.1f}" cy="{track_y + track_h / 2:.1f}" r="6" '
            f'fill="#ffffff" stroke="#58a6ff" stroke-width="2"/>'
        )

    legend = [
        (COLOR_EASY, "简单", easy, left),
        (COLOR_MEDIUM, "中等", medium, left + 150),
        (COLOR_HARD, "困难", hard, left + 300),
    ]
    legend_svg = ""
    for color, label, value, lx in legend:
        legend_svg += (
            f'<circle cx="{lx + 6}" cy="168" r="4" fill="{color}"/>'
            f'<text x="{lx + 18}" y="172" font-family="{FONT}" font-size="12" '
            f'fill="{COLOR_MUTED}">{label} {value}</text>'
        )

    other_svg = ""
    if stats.get("other"):
        other_svg = (
            f'<text x="{left + 450}" y="172" font-family="{FONT}" font-size="12" '
            f'fill="{COLOR_MUTED}">其他 {stats["other"]}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="LeetCode 同步进度 {synced}/{total}">
  <defs>
    <linearGradient id="bar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#58a6ff"/>
      <stop offset="55%" stop-color="#a371f7"/>
      <stop offset="100%" stop-color="#f778ba"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="16" fill="{COLOR_BG}" stroke="{COLOR_BORDER}"/>
  <text x="{left}" y="46" font-family="{FONT}" font-size="17" font-weight="600" fill="{COLOR_TITLE}">LeetCode 同步进度</text>
  <text x="{left}" y="72" font-family="{FONT}" font-size="13" fill="{COLOR_MUTED}">{synced} / {total} 道题目已同步</text>
  <text x="{WIDTH - 32}" y="56" text-anchor="end" font-family="{FONT}" font-size="30" font-weight="700" fill="url(#bar)">{percent:.1f}%</text>
  <rect x="{left}" y="{track_y}" width="{width}" height="{track_h}" rx="{track_h / 2}" fill="{COLOR_TRACK}"/>
  <rect x="{left}" y="{track_y}" width="{fill_w:.1f}" height="{track_h}" rx="{track_h / 2}" fill="url(#bar)"/>
  {knob}
  <rect x="{easy_x:.1f}" y="{dist_y}" width="{easy_w:.1f}" height="{dist_h}" rx="4" fill="{COLOR_EASY}"/>
  <rect x="{medium_x:.1f}" y="{dist_y}" width="{medium_w:.1f}" height="{dist_h}" rx="4" fill="{COLOR_MEDIUM}"/>
  <rect x="{hard_x:.1f}" y="{dist_y}" width="{hard_w:.1f}" height="{dist_h}" rx="4" fill="{COLOR_HARD}"/>
  {legend_svg}
  {other_svg}
  <text x="{left}" y="192" font-family="{FONT}" font-size="11" fill="{COLOR_FAINT}">最近更新 {stats['updated']}</text>
  <text x="{WIDTH - 32}" y="192" text-anchor="end" font-family="{FONT}" font-size="11" fill="{COLOR_FAINT}">LeetACHub</text>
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
