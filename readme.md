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
共 116 道题目。

| 编号 | 题目 | 难度 | 标签 | 代码 |
| --- | --- | --- | --- | --- |
| LCR 029 | [循环有序列表的插入](solutions/LCR029-4ueAj6/) | 中等 | 链表 | [java](solutions/LCR029-4ueAj6/) |
| LCP 44 | [开幕式焰火](solutions/LCP44-sZ59z6/) | 简单 | 树、深度优先搜索、广度优先搜索、哈希表、二叉树 | [java](solutions/LCP44-sZ59z6/) |
| 1 | [两数之和](solutions/0001-two-sum/) | 简单 | 数组、哈希表 | [java](solutions/0001-two-sum/) |
| 2 | [两数相加](solutions/0002-add-two-numbers/) | 中等 | 递归、链表、数学 | [java](solutions/0002-add-two-numbers/) |
| 24 | [两两交换链表中的节点](solutions/0024-swap-nodes-in-pairs/) | 中等 | 递归、链表 | [java](solutions/0024-swap-nodes-in-pairs/) |
| 25 | [K 个一组翻转链表](solutions/0025-reverse-nodes-in-k-group/) | 困难 | 递归、链表 | [java](solutions/0025-reverse-nodes-in-k-group/) |
| 82 | [删除排序链表中的重复元素 II](solutions/0082-remove-duplicates-from-sorted-list-ii/) | 中等 | 链表、双指针 | [java](solutions/0082-remove-duplicates-from-sorted-list-ii/) |
| 83 | [删除排序链表中的重复元素](solutions/0083-remove-duplicates-from-sorted-list/) | 简单 | 链表 | [java](solutions/0083-remove-duplicates-from-sorted-list/) |
| 86 | [分隔链表](solutions/0086-partition-list/) | 中等 | 链表、双指针 | [java](solutions/0086-partition-list/) |
| 92 | [反转链表 II](solutions/0092-reverse-linked-list-ii/) | 中等 | 链表 | [java](solutions/0092-reverse-linked-list-ii/) |
| 94 | [二叉树的中序遍历](solutions/0094-binary-tree-inorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0094-binary-tree-inorder-traversal/) |
| 104 | [二叉树的最大深度](solutions/0104-maximum-depth-of-binary-tree/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0104-maximum-depth-of-binary-tree/) |
| 111 | [二叉树的最小深度](solutions/0111-minimum-depth-of-binary-tree/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [python3](solutions/0111-minimum-depth-of-binary-tree/) |
| 112 | [路径总和](solutions/0112-path-sum/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0112-path-sum/) |
| 129 | [求根节点到叶节点数字之和](solutions/0129-sum-root-to-leaf-numbers/) | 中等 | 树、深度优先搜索、二叉树 | [java](solutions/0129-sum-root-to-leaf-numbers/) |
| 144 | [二叉树的前序遍历](solutions/0144-binary-tree-preorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0144-binary-tree-preorder-traversal/) |
| 145 | [二叉树的后序遍历](solutions/0145-binary-tree-postorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0145-binary-tree-postorder-traversal/) |
| 147 | [对链表进行插入排序](solutions/0147-insertion-sort-list/) | 中等 | 链表、排序 | [java](solutions/0147-insertion-sort-list/) |
| 160 | [相交链表](solutions/0160-intersection-of-two-linked-lists/) | 简单 | 哈希表、链表、双指针 | [java](solutions/0160-intersection-of-two-linked-lists/) |
| 175 | [组合两个表](solutions/0175-combine-two-tables/) | 简单 | 数据库 | [mysql](solutions/0175-combine-two-tables/) |
| 176 | [第二高的薪水](solutions/0176-second-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0176-second-highest-salary/) |
| 177 | [第N高的薪水](solutions/0177-nth-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0177-nth-highest-salary/) |
| 178 | [分数排名](solutions/0178-rank-scores/) | 中等 | 数据库 | [mysql](solutions/0178-rank-scores/) |
| 180 | [连续出现的数字](solutions/0180-consecutive-numbers/) | 中等 | 数据库 | [mysql](solutions/0180-consecutive-numbers/) |
| 183 | [从不订购的客户](solutions/0183-customers-who-never-order/) | 简单 | 数据库 | [mysql](solutions/0183-customers-who-never-order/) |
| 184 | [部门工资最高的员工](solutions/0184-department-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0184-department-highest-salary/) |
| 185 | [部门工资前三高的所有员工](solutions/0185-department-top-three-salaries/) | 困难 | 数据库 | [mysql](solutions/0185-department-top-three-salaries/) |
| 197 | [上升的温度](solutions/0197-rising-temperature/) | 简单 | 数据库 | [mysql](solutions/0197-rising-temperature/) |
| 199 | [二叉树的右视图](solutions/0199-binary-tree-right-side-view/) | 中等 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0199-binary-tree-right-side-view/) |
| 203 | [移除链表元素](solutions/0203-remove-linked-list-elements/) | 简单 | 递归、链表 | [java](solutions/0203-remove-linked-list-elements/) |
| 206 | [反转链表](solutions/0206-reverse-linked-list/) | 简单 | 递归、链表 | [java](solutions/0206-reverse-linked-list/) |
| 219 | [存在重复元素 II](solutions/0219-contains-duplicate-ii/) | 简单 | 数组、哈希表、滑动窗口 | [java](solutions/0219-contains-duplicate-ii/) |
| 234 | [回文链表](solutions/0234-palindrome-linked-list/) | 简单 | 栈、递归、链表、双指针 | [java](solutions/0234-palindrome-linked-list/) |
| 237 | [删除链表中的节点](solutions/0237-delete-node-in-a-linked-list/) | 中等 | 链表 | [java](solutions/0237-delete-node-in-a-linked-list/) |
| 262 | [行程和用户](solutions/0262-trips-and-users/) | 困难 | 数据库 | [mysql](solutions/0262-trips-and-users/) |
| 328 | [奇偶链表](solutions/0328-odd-even-linked-list/) | 中等 | 链表 | [java](solutions/0328-odd-even-linked-list/) |
| 404 | [左叶子之和](solutions/0404-sum-of-left-leaves/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0404-sum-of-left-leaves/) |
| 445 | [两数相加 II](solutions/0445-add-two-numbers-ii/) | 中等 | 栈、链表、数学 | [java](solutions/0445-add-two-numbers-ii/) |
| 550 | [游戏玩法分析 IV](solutions/0550-game-play-analysis-iv/) | 中等 | 数据库 | [mysql](solutions/0550-game-play-analysis-iv/) |
| 570 | [至少有5名直接下属的经理](solutions/0570-managers-with-at-least-5-direct-reports/) | 中等 | 数据库 | [mysql](solutions/0570-managers-with-at-least-5-direct-reports/) |
| 584 | [寻找用户推荐人](solutions/0584-find-customer-referee/) | 简单 | 数据库 | [mysql](solutions/0584-find-customer-referee/) |
| 585 | [2016年的投资](solutions/0585-investments-in-2016/) | 中等 | 数据库 | [mysql](solutions/0585-investments-in-2016/) |
| 586 | [订单最多的客户](solutions/0586-customer-placing-the-largest-number-of-orders/) | 简单 | 数据库 | [mysql](solutions/0586-customer-placing-the-largest-number-of-orders/) |
| 595 | [大的国家](solutions/0595-big-countries/) | 简单 | 数据库 | [mysql](solutions/0595-big-countries/) |
| 596 | [至少 5 名学生的课](solutions/0596-classes-with-at-least-5-students/) | 简单 | 数据库 | [mysql](solutions/0596-classes-with-at-least-5-students/) |
| 601 | [体育馆的人流量](solutions/0601-human-traffic-of-stadium/) | 困难 | 数据库 | [mysql](solutions/0601-human-traffic-of-stadium/) |
| 602 | [好友申请 II ：谁有最多的好友](solutions/0602-friend-requests-ii-who-has-the-most-friends/) | 中等 | 数据库 | [mysql](solutions/0602-friend-requests-ii-who-has-the-most-friends/) |
| 607 | [销售员](solutions/0607-sales-person/) | 简单 | 数据库 | [mysql](solutions/0607-sales-person/) |
| 608 | [树节点](solutions/0608-tree-node/) | 中等 | 数据库 | [mysql](solutions/0608-tree-node/) |
| 619 | [只出现一次的最大数字](solutions/0619-biggest-single-number/) | 简单 | 数据库 | [mysql](solutions/0619-biggest-single-number/) |
| 643 | [子数组最大平均数 I](solutions/0643-maximum-average-subarray-i/) | 简单 | 数组、滑动窗口 | [java](solutions/0643-maximum-average-subarray-i/) |
| 671 | [二叉树中第二小的节点](solutions/0671-second-minimum-node-in-a-binary-tree/) | 简单 | 树、深度优先搜索、二叉树 | [java](solutions/0671-second-minimum-node-in-a-binary-tree/) |
| 817 | [链表组件](solutions/0817-linked-list-components/) | 中等 | 数组、哈希表、链表 | [java](solutions/0817-linked-list-components/) |
| 872 | [叶子相似的树](solutions/0872-leaf-similar-trees/) | 简单 | 树、深度优先搜索、二叉树 | [java](solutions/0872-leaf-similar-trees/) |
| 876 | [链表的中间结点](solutions/0876-middle-of-the-linked-list/) | 简单 | 链表、双指针 | [java](solutions/0876-middle-of-the-linked-list/) |
| 1019 | [链表中的下一个更大节点](solutions/1019-next-greater-node-in-linked-list/) | 中等 | 栈、数组、链表、单调栈 | [java](solutions/1019-next-greater-node-in-linked-list/) |
| 1045 | [买下所有产品的客户](solutions/1045-customers-who-bought-all-products/) | 中等 | 数据库 | [mysql](solutions/1045-customers-who-bought-all-products/) |
| 1070 | [产品销售分析 III](solutions/1070-product-sales-analysis-iii/) | 中等 | 数据库 | [mysql](solutions/1070-product-sales-analysis-iii/) |
| 1075 | [项目员工 I](solutions/1075-project-employees-i/) | 简单 | 数据库 | [mysql](solutions/1075-project-employees-i/) |
| 1084 | [销售分析 III](solutions/1084-sales-analysis-iii/) | 简单 | 数据库 | [mysql](solutions/1084-sales-analysis-iii/) |
| 1141 | [查询近 30 天活跃用户数 I](solutions/1141-user-activity-for-the-past-30-days-i/) | 简单 | 数据库 | [mysql](solutions/1141-user-activity-for-the-past-30-days-i/) |
| 1158 | [市场分析 I](solutions/1158-market-analysis-i/) | 中等 | 数据库 | [mysql](solutions/1158-market-analysis-i/) |
| 1164 | [指定日期的产品价格](solutions/1164-product-price-at-a-given-date/) | 中等 | 数据库 | [mysql](solutions/1164-product-price-at-a-given-date/) |
| 1174 | [即时食物配送 II](solutions/1174-immediate-food-delivery-ii/) | 中等 | 数据库 | [mysql](solutions/1174-immediate-food-delivery-ii/) |
| 1179 | [重新格式化部门表](solutions/1179-reformat-department-table/) | 简单 | 数据库 | [mysql](solutions/1179-reformat-department-table/) |
| 1193 | [每月交易 I](solutions/1193-monthly-transactions-i/) | 中等 | 数据库 | [mysql](solutions/1193-monthly-transactions-i/) |
| 1211 | [查询结果的质量和占比](solutions/1211-queries-quality-and-percentage/) | 简单 | 数据库 | [mysql](solutions/1211-queries-quality-and-percentage/) |
| 1251 | [平均售价](solutions/1251-average-selling-price/) | 简单 | 数据库 | [mysql](solutions/1251-average-selling-price/) |
| 1280 | [学生们参加各科测试的次数](solutions/1280-students-and-examinations/) | 简单 | 数据库 | [mysql](solutions/1280-students-and-examinations/) |
| 1290 | [二进制链表转整数](solutions/1290-convert-binary-number-in-a-linked-list-to-integer/) | 简单 | 链表、数学 | [java](solutions/1290-convert-binary-number-in-a-linked-list-to-integer/) |
| 1321 | [餐馆营业额变化增长](solutions/1321-restaurant-growth/) | 中等 | 数据库 | [mysql](solutions/1321-restaurant-growth/) |
| 1341 | [电影评分](solutions/1341-movie-rating/) | 中等 | 数据库 | [mysql](solutions/1341-movie-rating/) |
| 1343 | [大小为 K 且平均值大于等于阈值的子数组数目](solutions/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | 中等 | 数组、滑动窗口 | [java](solutions/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) |
| 1407 | [排名靠前的旅行者](solutions/1407-top-travellers/) | 简单 | 数据库 | [mysql](solutions/1407-top-travellers/) |
| 1448 | [统计二叉树中好节点的数目](solutions/1448-count-good-nodes-in-binary-tree/) | 中等 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/1448-count-good-nodes-in-binary-tree/) |
| 1456 | [定长子串中元音的最大数目](solutions/1456-maximum-number-of-vowels-in-a-substring-of-given-length/) | 中等 | 字符串、滑动窗口 | [java](solutions/1456-maximum-number-of-vowels-in-a-substring-of-given-length/) |
| 1457 | [二叉树中的伪回文路径](solutions/1457-pseudo-palindromic-paths-in-a-binary-tree/) | 中等 | 位运算、树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/1457-pseudo-palindromic-paths-in-a-binary-tree/) |
| 1517 | [查找拥有有效邮箱的用户](solutions/1517-find-users-with-valid-e-mails/) | 简单 | 数据库 | [mysql](solutions/1517-find-users-with-valid-e-mails/) |
| 1527 | [患某种疾病的患者](solutions/1527-patients-with-a-condition/) | 简单 | 数据库 | [mysql](solutions/1527-patients-with-a-condition/) |
| 1633 | [各赛事的用户注册率](solutions/1633-percentage-of-users-attended-a-contest/) | 简单 | 数据库 | [mysql](solutions/1633-percentage-of-users-attended-a-contest/) |
| 1652 | [拆炸弹](solutions/1652-defuse-the-bomb/) | 简单 | 数组、滑动窗口 | [java](solutions/1652-defuse-the-bomb/) |
| 1667 | [修复表中的名字](solutions/1667-fix-names-in-a-table/) | 简单 | 数据库 | [mysql](solutions/1667-fix-names-in-a-table/) |
| 1669 | [合并两个链表](solutions/1669-merge-in-between-linked-lists/) | 中等 | 链表 | [java](solutions/1669-merge-in-between-linked-lists/) |
| 1721 | [交换链表中的节点](solutions/1721-swapping-nodes-in-a-linked-list/) | 中等 | 链表、双指针 | [java](solutions/1721-swapping-nodes-in-a-linked-list/) |
| 1729 | [求关注者的数量](solutions/1729-find-followers-count/) | 简单 | 数据库 | [mysql](solutions/1729-find-followers-count/) |
| 1731 | [每位经理的下属员工数量](solutions/1731-the-number-of-employees-which-report-to-each-employee/) | 简单 | 数据库 | [mysql](solutions/1731-the-number-of-employees-which-report-to-each-employee/) |
| 1812 | [判断国际象棋棋盘中一个格子的颜色](solutions/1812-determine-color-of-a-chessboard-square/) | 简单 | 数学、字符串 | [java](solutions/1812-determine-color-of-a-chessboard-square/) |
| 1873 | [计算特殊奖金](solutions/1873-calculate-special-bonus/) | 简单 | 数据库 | [mysql](solutions/1873-calculate-special-bonus/) |
| 1907 | [按分类统计薪水](solutions/1907-count-salary-categories/) | 中等 | 数据库 | [mysql](solutions/1907-count-salary-categories/) |
| 1934 | [确认率](solutions/1934-confirmation-rate/) | 中等 | 数据库 | [mysql](solutions/1934-confirmation-rate/) |
| 1978 | [上级经理已离职的公司员工](solutions/1978-employees-whose-manager-left-the-company/) | 简单 | 数据库 | [mysql](solutions/1978-employees-whose-manager-left-the-company/) |
| 2058 | [找出临界点之间的最小和最大距离](solutions/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) | 中等 | 链表 | [java](solutions/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) |
| 2074 | [反转偶数长度组的节点](solutions/2074-reverse-nodes-in-even-length-groups/) | 中等 | 链表 | [java](solutions/2074-reverse-nodes-in-even-length-groups/) |
| 2090 | [半径为 k 的子数组平均值](solutions/2090-k-radius-subarray-averages/) | 中等 | 数组、滑动窗口 | [java](solutions/2090-k-radius-subarray-averages/) |
| 2095 | [删除链表的中间节点](solutions/2095-delete-the-middle-node-of-a-linked-list/) | 中等 | 链表、双指针 | [java](solutions/2095-delete-the-middle-node-of-a-linked-list/) |
| 2130 | [链表最大孪生和](solutions/2130-maximum-twin-sum-of-a-linked-list/) | 中等 | 栈、链表、双指针 | [java](solutions/2130-maximum-twin-sum-of-a-linked-list/) |
| 2181 | [合并零之间的节点](solutions/2181-merge-nodes-in-between-zeros/) | 中等 | 链表、模拟 | [java](solutions/2181-merge-nodes-in-between-zeros/) |
| 2487 | [从链表中移除节点](solutions/2487-remove-nodes-from-linked-list/) | 中等 | 栈、递归、链表、单调栈 | [java](solutions/2487-remove-nodes-from-linked-list/) |
| 2807 | [在链表中插入最大公约数](solutions/2807-insert-greatest-common-divisors-in-linked-list/) | 中等 | 链表、数学、数论 | [java](solutions/2807-insert-greatest-common-divisors-in-linked-list/) |
| 2816 | [翻倍以链表形式表示的数字](solutions/2816-double-a-number-represented-as-a-linked-list/) | 中等 | 栈、链表、数学 | [java](solutions/2816-double-a-number-represented-as-a-linked-list/) |
| 3217 | [从链表中移除在数组中存在的节点](solutions/3217-delete-nodes-from-linked-list-present-in-array/) | 中等 | 数组、哈希表、链表 | [java](solutions/3217-delete-nodes-from-linked-list-present-in-array/) |
| 3374 | [首字母大写 II](solutions/3374-first-letter-capitalization-ii/) | 困难 | 数据库 | [mysql](solutions/3374-first-letter-capitalization-ii/) |
| 3421 | [查找进步的学生](solutions/3421-find-students-who-improved/) | 中等 | 数据库 | [mysql](solutions/3421-find-students-who-improved/) |
| 3436 | [查找合法邮箱](solutions/3436-find-valid-emails/) | 简单 | 数据库 | [mysql](solutions/3436-find-valid-emails/) |
| 3465 | [查找具有有效序列号的产品](solutions/3465-find-products-with-valid-serial-numbers/) | 简单 | 数据库 | [mysql](solutions/3465-find-products-with-valid-serial-numbers/) |
| 3475 | [DNA 模式识别](solutions/3475-dna-pattern-recognition/) | 中等 | 数据库 | [mysql](solutions/3475-dna-pattern-recognition/) |
| 3497 | [分析订阅转化](solutions/3497-analyze-subscription-conversion/) | 中等 | 数据库 | [mysql](solutions/3497-analyze-subscription-conversion/) |
| 3521 | [查找推荐产品对](solutions/3521-find-product-recommendation-pairs/) | 中等 | 数据库 | [mysql](solutions/3521-find-product-recommendation-pairs/) |
| 3554 | [查找类别推荐对](solutions/3554-find-category-recommendation-pairs/) | 困难 | 数据库 | [mysql](solutions/3554-find-category-recommendation-pairs/) |
| 3564 | [季节性销售分析](solutions/3564-seasonal-sales-analysis/) | 中等 | 数据库 | [mysql](solutions/3564-seasonal-sales-analysis/) |
| 3570 | [查找无可用副本的书籍](solutions/3570-find-books-with-no-available-copies/) | 简单 | 数据库 | [mysql](solutions/3570-find-books-with-no-available-copies/) |
| 3580 | [寻找持续进步的员工](solutions/3580-find-consistently-improving-employees/) | 中等 | 数据库 | [mysql](solutions/3580-find-consistently-improving-employees/) |
| 3586 | [寻找 COVID 康复患者](solutions/3586-find-covid-recovery-patients/) | 中等 | 数据库 | [mysql](solutions/3586-find-covid-recovery-patients/) |
| 3601 | [寻找燃油效率提升的驾驶员](solutions/3601-find-drivers-with-improved-fuel-efficiency/) | 中等 | 数据库 | [mysql](solutions/3601-find-drivers-with-improved-fuel-efficiency/) |
| 3611 | [查找超预订员工](solutions/3611-find-overbooked-employees/) | 中等 | 数据库 | [mysql](solutions/3611-find-overbooked-employees/) |
| 3793 | [查找高 tokens 使用量的用户](solutions/3793-find-users-with-high-token-usage/) | 简单 | - | [mysql](solutions/3793-find-users-with-high-token-usage/) |
<!-- LEETCODE_TOPICS_END -->
