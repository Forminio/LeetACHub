仓库 → Settings → Secrets and variables → Actions → New repository secret，逐个添加：

| Secret 名称 | 必填 | 说明 |
|---|---|---|
| `LEETCODE_SESSION` | 是 | 登录 leetcode.cn 后浏览器 Cookie 中 `LEETCODE_SESSION` 的值，代表登录态 |
| `LEETCODE_CSRFTOKEN` | 是 | 同一 Cookie 中的 `csrftoken` 值，用于 `x-csrftoken` 校验 |
| `LEETCODE_USERNAME` | 是 | leetcode.cn 的用户名（个人主页 `leetcode.cn/u/xxxx/` 里的 `xxxx`），用于查询最近提交 |
| `SMTP_HOST` | 是 | SMTP 服务器地址，如 QQ 邮箱 `smtp.qq.com`、163 `smtp.163.com` |
| `SMTP_PORT` | 是 | SMTP SSL 端口，通常 `465` |
| `SMTP_USER` | 是 | 发件邮箱地址，也是 SMTP 登录账号 |
| `SMTP_PASS` | 是 | 邮箱 SMTP 授权码（不是登录密码，需在邮箱设置中单独开启并生成） |
| `MAIL_TO` | 是 | 收件邮箱地址，多个可用英文逗号分隔 |

注意事项：
- Cookie 会过期（通常几周到几个月），过期后日志里会出现 GraphQL 返回未登录/空数据，需要重新登录 leetcode.cn 抓取新的 `LEETCODE_SESSION` 和 `csrftoken` 并更新 Secret。
- GitHub Actions 的 `schedule` 触发会有几分钟到几十分钟的延迟，且仓库连续 60 天无活动时定时任务会被自动暂停。
- 首次建议在 Actions 页面用 `Run workflow` 手动触发验证。
