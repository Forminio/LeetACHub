"""全局配置：集中读取仓库根目录的 config.yml，供 tools/ 下所有脚本使用。"""

from __future__ import annotations

from pathlib import Path

import yaml


def find_repo_root() -> Path:
    """从脚本所在目录向上找 .git 定位仓库根，脚本放哪个子目录都能用。"""
    here = Path(__file__).resolve().parent
    for candidate in (here, *here.parents):
        if (candidate / ".git").exists():
            return candidate
    return here


def _flag(value, default: bool = False) -> bool:
    """把 YAML 里的开关值转成 bool，兼容 true/false 写成字符串的情况。"""
    if isinstance(value, bool):
        return value
    if value is None:
        return default
    if isinstance(value, str):
        return value.strip().lower() in {"true", "yes", "on", "1"}
    return bool(value)


class Config:
    """config.yml 的类型化视图，路径统一相对仓库根解析。"""

    def __init__(self, data: dict, root: Path):
        self.raw = data or {}
        self.root = root

        sync = self.raw.get("sync") or {}
        self.page_size = int(sync.get("page_size", 20))
        self.max_pages = int(sync.get("max_pages", 500))
        self.max_new_per_run = int(sync.get("max_new_per_run", 60))
        self.detail_delay = float(sync.get("detail_delay", 1.5))
        self.lookup_delay = float(sync.get("lookup_delay", 0.3))
        self.rate_limit_wait = int(sync.get("rate_limit_wait", 60))
        self.rate_limit_retries = int(sync.get("rate_limit_retries", 1))

        daily = self.raw.get("daily") or {}
        self.random_from_repo = _flag(daily.get("random_from_repo", False))
        self.problem_slug = str(daily.get("problem_slug", "two-sum"))
        self.lang = str(daily.get("lang", "java"))
        self.poll_interval = int(daily.get("poll_interval", 3))
        self.poll_max_attempts = int(daily.get("poll_max_attempts", 40))

        progress = self.raw.get("progress") or {}
        self.progress_enabled = bool(progress.get("enabled", True))
        self.progress_ac_total = int(progress.get("ac_total", 0))

        paths = self.raw.get("paths") or {}
        self.solutions_dir = self._path(paths.get("solutions", "solutions"))
        self.synced_file = self._path(paths.get("synced", "synced_ids.json"))
        self.readme_file = self._path(paths.get("readme", "README.md"))
        self.index_file = self._path(paths.get("index", "docs/problems-index.md"))
        self.topic_index_file = self._path(
            paths.get("topic_index", "docs/problems-by-topic.md")
        )
        self.daily_log = self._path(paths.get("daily_log", "docs/submission-log.md"))
        self.progress_svg = self._path(paths.get("progress_svg", "docs/assets/progress.svg"))

    @classmethod
    def load(cls, path: str | Path | None = None, root: Path | None = None) -> "Config":
        root = root or find_repo_root()
        cfg_path = Path(path) if path else root / "config.yml"
        data: dict = {}
        if cfg_path.exists():
            with cfg_path.open(encoding="utf-8") as fh:
                data = yaml.safe_load(fh) or {}
        return cls(data, root)

    def _path(self, value: str) -> Path:
        p = Path(value)
        return p if p.is_absolute() else self.root / p

    def rel(self, path: Path) -> str:
        """相对仓库根的路径，用于 README / 索引里的链接。"""
        try:
            return path.resolve().relative_to(self.root).as_posix()
        except ValueError:
            return path.as_posix()
