分两部分：先取力扣的登录凭据，再取 QQ 邮箱的 SMTP 授权码。

## 一、拿力扣的三个值

**1. `LEETCODE_SESSION` 和 `LEETCODE_CSRFTOKEN`（来自 Cookie）**

1. 用 Chrome/Edge 打开 `https://leetcode.cn`，确认已登录（右上角有头像）。
2. 按 `F12` 打开开发者工具 → 切到 **Application（应用）** 面板 → 左侧 **Storage → Cookies → `https://leetcode.cn`**。
3. 在列表里找到两行，复制它们的 **Value** 列：
   - `LEETCODE_SESSION` → 填给 `LEETCODE_SESSION`
   - `csrftoken` → 填给 `LEETCODE_CSRFTOKEN`

> 备用方式：切到 **Network（网络）** 面板，筛选框输入 `graphql`，刷新页面，点开任意一个 graphql 请求 → Request Headers 里的 `Cookie` 一长串，从中截取 `LEETCODE_SESSION=xxx` 和 `csrftoken=xxx` 的值。

**2. `LEETCODE_USERNAME`**

点右上角头像 → 进入个人主页，地址栏形如：

```
https://leetcode.cn/u/abc12345/
```

`abc12345` 就是 `LEETCODE_USERNAME`。脚本用它去查 `recentAcSubmissionList`，所以必须是这个主页 slug，不是昵称。

## 二、拿 QQ 邮箱的 SMTP 授权码

1. 电脑浏览器登录 `https://mail.qq.com`。
2. 顶部 **设置** → **账号**（新版可能叫“账号与安全”）。
3. 找到 **“POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务”** 区块。
4. 开启 **POP3/SMTP服务**（或 IMAP/SMTP 服务），按提示用手机发短信验证。
5. 验证通过后页面会给出一串 **16 位授权码**，只显示一次，立刻复制保存。

对应的 5 个值：

| Secret | 填什么 | 示例 |
|---|---|---|
| `SMTP_HOST` | QQ 邮箱 SMTP 服务器 | `smtp.qq.com` |
| `SMTP_PORT` | SSL 端口 | `465` |
| `SMTP_USER` | 你的完整 QQ 邮箱地址 | `123456@qq.com` |
| `SMTP_PASS` | 上一步拿到的 16 位授权码 | `abcdefghijklmnop` |
| `MAIL_TO` | 收件地址，可以就是自己 | `123456@qq.com` |

注意：`SMTP_PASS` 填的是**授权码**，不是 QQ 登录密码；填密码会报 `535 Authentication failed`。

## 三、填进 GitHub Secrets

仓库 → **Settings** → 左侧 **Secrets and variables → Actions** → **New repository secret**，逐个新建 8 个，名字必须和脚本里完全一致（全大写、下划线）：

```
LEETCODE_SESSION
LEETCODE_CSRFTOKEN
LEETCODE_USERNAME
SMTP_HOST
SMTP_PORT
SMTP_USER
SMTP_PASS
MAIL_TO
```

粘贴时注意：值前后不要带引号、不要带空格、不要带换行。

## 四、本地先测一次（推荐）

在 `d:\脚本` 下存好 `leetcode_daily.py`，PowerShell 里临时设置环境变量再跑，能提前发现 Cookie 或授权码问题：

```powershell
$env:LEETCODE_SESSION = "粘贴"
$env:LEETCODE_CSRFTOKEN = "粘贴"
$env:LEETCODE_USERNAME = "粘贴"
$env:SMTP_HOST = "smtp.qq.com"
$env:SMTP_PORT = "465"
$env:SMTP_USER = "123456@qq.com"
$env:SMTP_PASS = "授权码"
$env:MAIL_TO = "123456@qq.com"
python leetcode_daily.py
```

> 本地跑一次会真的提交一次，之后当天再跑就会输出“今日已提交，跳过”，属于正常现象。

## 五、两个容易踩的坑

- **Cookie 会过期**：`LEETCODE_SESSION` 一般几周~几个月失效（改密码、退出登录会立即失效）。失效表现是日志里拉取到 0 条记录、提交接口返回未登录，此时重新按第一步抓一次 Cookie 更新 Secret 即可。
- **Actions 上要手动跑一次**：第一次配置完，去仓库 **Actions** → 左侧 `LeetCode Daily Submit` → **Run workflow** 手动触发，确认日志正常、邮件收到。定时任务本身会有几分钟延迟，属正常。
