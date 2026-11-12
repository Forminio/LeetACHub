# LeetCode 自动提交 - GitHub Secrets 配置清单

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

## ⚠️ 核心注意事项
1. **格式要求**：粘贴 Secret 的值时，**不要带引号、空格或换行**。
2. **Cookie 过期**：`LEETCODE_SESSION` 通常几周到几个月会失效。若 Actions 日志提示未登录或拉取不到记录，需重新抓取 Cookie 并更新此 Secret。
3. **首次测试**：配置完成后，前往仓库的 **Actions** 页面，选择对应工作流，点击 **Run workflow** 手动触发一次，验证是否成功。
4. **防休眠**：GitHub Actions 若连续 60 天仓库无活动会暂停定时任务，建议偶尔提交一次代码或手动触发。

<!-- LEETCODE_TOPICS_START -->
共 2 道题目。

| 编号 | 题目 | 难度 | 标签 | 代码 |
| --- | --- | --- | --- | --- |
| LCR 029 | [循环有序列表的插入](solutions/LCR029-4ueAj6/) | MEDIUM | Linked List | [java](solutions/LCR029-4ueAj6/) |
| LCP 44 | [开幕式焰火](solutions/LCP44-sZ59z6/) | EASY | Tree、Depth-First Search、Breadth-First Search、Hash Table、Binary Tree | [java](solutions/LCP44-sZ59z6/) |
<!-- LEETCODE_TOPICS_END -->
