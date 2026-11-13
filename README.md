# LeetACHub

每日自动同步 [leetcode.cn](https://leetcode.cn) 上已 AC 的题解代码，并生成题号索引、专题索引、进度条与提交日志。

<!-- LEETCODE_TOPICS_START -->
## 同步概览

<div style="max-width:640px;padding:16px 20px;border:1px solid rgba(140,140,140,0.3);border-radius:12px;"><div style="display:flex;align-items:baseline;gap:8px;margin-bottom:10px;"><span style="font-size:28px;font-weight:700;line-height:1.1;">98.9%</span><span style="font-size:14px;color:#8b949e;">348 / 352</span></div><div style="height:12px;border-radius:6px;background-color:#e0e0e0;overflow:hidden;"><div style="display:flex;height:100%;width:98.86%;border-radius:6px;overflow:hidden;"><div style="width:52.30%;height:100%;background-color:#00B8A3;"></div><div style="width:43.97%;height:100%;background-color:#FFC01E;"></div><div style="width:3.74%;height:100%;background-color:#FF375F;"></div></div></div><div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:10px;font-size:13px;color:#8b949e;"><span style="white-space:nowrap;"><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background-color:#00B8A3;margin-right:6px;"></span>简单 <strong>182</strong></span><span style="white-space:nowrap;"><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background-color:#FFC01E;margin-right:6px;"></span>中等 <strong>153</strong></span><span style="white-space:nowrap;"><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background-color:#FF375F;margin-right:6px;"></span>困难 <strong>13</strong></span></div><div style="margin-top:6px;font-size:12px;color:#8b949e;">最近更新 2026-11-13 13:19:16</div></div>
<!-- LEETCODE_TOPICS_END -->

## 仓库结构

| 路径 | 说明 |
| :--- | :--- |
| `tools/sync_ac.py` | 拉取已 AC 的题解代码，写入 `problems/` |
| `tools/leetcode_daily.py` | 每日提醒 + 当日无 AC 时保底提交 |
| `tools/gen_progress.py` | 生成顶部 SVG 进度条 |
| `tools/config.py` | 统一读取 `config.yml` 的配置类 |
| `config.yml` | 所有可调参数：每轮同步题数、保底题目、路径等 |
| `docs/` | 自动生成的文档：题号索引、专题索引、提交日志、进度条图片 |
| `problems/` | 每道题一个目录，内含代码与题目说明 |
| `synced_ids.json` | 同步台账，记录每道题最新一次 AC |

## 定时任务

| 时间（北京时间） | 动作 |
| :--- | :--- |
| 每天 19:00 | 同步 AC 代码 + 晚间提醒 |
| 每天 22:00 | 同步 + 当日没有 AC 时保底提交 |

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
