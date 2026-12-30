# LeetACHub

每日自动同步 [leetcode.cn](https://leetcode.cn) 上已 AC 的题解代码，并生成题号索引、专题索引、进度条与提交日志。

<!-- LEETCODE_TOPICS_START -->
![同步进度](docs/assets/progress.svg)

## 当前索引

| 项目 | 数量 / 位置 |
| --- | --- |
| LeetCode 已同步题目数 | 372 |
| 题库 AC 总数 | 375 |
| 简单 | 188 |
| 中等 | 170 |
| 困难 | 14 |
| 覆盖专题 | 70 |
| 数据文件 | [synced_ids.json](synced_ids.json) |
| 按题号索引 | [docs/problems-index.md](docs/problems-index.md) |
| 按专题索引 | [docs/problems-by-topic.md](docs/problems-by-topic.md) |
| 代码目录 | [problems/](problems/) |
| 同步脚本 | [tools/sync_ac.py](tools/sync_ac.py) |
| 最近更新 | 2026-12-30 19:30 |
<!-- LEETCODE_TOPICS_END -->

## 仓库结构

| 路径 | 说明 |
| :--- | :--- |
| `tools/sync_ac.py` | 拉取已 AC 的题解代码，写入 `problems/` |
| `tools/leetcode_daily.py` | 每日提醒 + 当日无 AC 时保底提交 |
| `tools/gen_progress.py` | 生成顶部 SVG 进度条 |
| `tools/config.py` | 统一读取 `config.yml` 的配置类 |
| `config.yml` | 所有可调参数：每轮同步题数、保底题目、随机抽题开关、路径等 |
| `docs/` | 自动生成的文档：题号索引、专题索引、提交日志、进度条图片 |
| `problems/` | 每道题一个目录，内含代码与题目说明 |
| `synced_ids.json` | 同步台账，记录每道题最新一次 AC |

## 定时任务

| 时间（北京时间） | 动作 |
| :--- | :--- |
| 每天 09:00 | 同步 AC 代码 + 提醒 |
| 每天 12:00 | 同步 + 当日没有 AC 时自动提交（可开启随机抽题） |

运行时间只能改 [.github/workflows/leetcode_daily.yml](.github/workflows/leetcode_daily.yml) 里的 `cron`，其余参数都在 [config.yml](config.yml) 里改。

## GitHub Secrets 配置清单

请在 GitHub 仓库的 **Settings → Secrets and variables → Actions** 中，点击 **New repository secret**，逐个添加以下 8 个变量：

| Secret 名称 | 必填 | 说明与获取方式 |
| :--- | :--- | :--- |
| `LEETCODE_SESSION` | 是 | 登录 leetcode.cn 后，F12 开发者工具 → Application → Cookies，复制 `LEETCODE_SESSION` 的值。 |
| `LEETCODE_CSRFTOKEN` | 是 | 同上位置，复制 `csrftoken` 的值。 |
| `LEETCODE_USERNAME` | 是 | 你的个人主页 URL 后缀（如主页为 `leetcode.cn/u/abc123/`，则填 `abc123`）。 |
| `SMTP_HOST` | 是 | 发件邮箱的 SMTP 服务器。QQ 邮箱填 `smtp.qq.com`。 |
| `SMTP_PORT` | 是 | SMTP SSL 端口，通常填 `465`。 |
| `SMTP_USER` | 是 | 你的完整发件邮箱地址（如 `123456@qq.com`）。 |
| `SMTP_PASS` | 是 | 邮箱 SMTP **授权码**（非登录密码，需在邮箱网页端设置中开启并获取）。 |
| `MAIL_TO` | 是 | 接收通知的邮箱地址（可与发件邮箱相同）。 |

### 核心注意事项

1. **格式要求**：粘贴 Secret 的值时，**不要带引号、空格或换行**。
2. **Cookie 过期**：`LEETCODE_SESSION` 通常几周到几个月会失效。若 Actions 日志提示未登录或拉取不到记录，需重新抓取 Cookie 并更新此 Secret。
3. **首次测试**：配置完成后，前往仓库的 **Actions** 页面，选择对应工作流，点击 **Run workflow** 手动触发一次，验证是否成功。
4. **防休眠**：GitHub Actions 若连续 60 天仓库无活动会暂停定时任务，建议偶尔提交一次代码或手动触发。
