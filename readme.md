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
共 236 道题目。

| 编号 | 题目 | 难度 | 标签 | 代码 |
| --- | --- | --- | --- | --- |
| LCR 029 | [循环有序列表的插入](solutions/LCR029-4ueAj6/) | 中等 | 链表 | [java](solutions/LCR029-4ueAj6/) |
| LCS 02 | [完成一半题目](solutions/LCS02-WqXACV/) | 简单 | 贪心、数组、哈希表、排序 | [java](solutions/LCS02-WqXACV/) |
| 面试题 01.01 | [判定字符是否唯一](solutions/面试题01.01-is-unique-lcci/) | 简单 | 位运算、哈希表、字符串、排序 | [java](solutions/面试题01.01-is-unique-lcci/) |
| LCP 44 | [开幕式焰火](solutions/LCP44-sZ59z6/) | 简单 | 树、深度优先搜索、广度优先搜索、哈希表、二叉树 | [java](solutions/LCP44-sZ59z6/) |
| 1 | [两数之和](solutions/0001-two-sum/) | 简单 | 数组、哈希表 | [java](solutions/0001-two-sum/) |
| 2 | [两数相加](solutions/0002-add-two-numbers/) | 中等 | 递归、链表、数学 | [java](solutions/0002-add-two-numbers/) |
| 5 | [最长回文子串](solutions/0005-longest-palindromic-substring/) | 中等 | 双指针、字符串、动态规划、Manacher 算法 | [java](solutions/0005-longest-palindromic-substring/) |
| 11 | [盛最多水的容器](solutions/0011-container-with-most-water/) | 中等 | 贪心、数组、双指针 | [java](solutions/0011-container-with-most-water/) |
| 15 | [三数之和](solutions/0015-3sum/) | 中等 | 数组、双指针、排序 | [java](solutions/0015-3sum/) |
| 16 | [最接近的三数之和](solutions/0016-3sum-closest/) | 中等 | 数组、双指针、排序 | [java](solutions/0016-3sum-closest/) |
| 19 | [删除链表的倒数第 N 个结点](solutions/0019-remove-nth-node-from-end-of-list/) | 中等 | 链表、双指针 | [java](solutions/0019-remove-nth-node-from-end-of-list/) |
| 21 | [合并两个有序链表](solutions/0021-merge-two-sorted-lists/) | 简单 | 递归、链表 | [java](solutions/0021-merge-two-sorted-lists/) |
| 24 | [两两交换链表中的节点](solutions/0024-swap-nodes-in-pairs/) | 中等 | 递归、链表 | [java](solutions/0024-swap-nodes-in-pairs/) |
| 25 | [K 个一组翻转链表](solutions/0025-reverse-nodes-in-k-group/) | 困难 | 递归、链表 | [java](solutions/0025-reverse-nodes-in-k-group/) |
| 26 | [删除有序数组中的重复项](solutions/0026-remove-duplicates-from-sorted-array/) | 简单 | 数组、双指针 | [java](solutions/0026-remove-duplicates-from-sorted-array/) |
| 27 | [移除元素](solutions/0027-remove-element/) | 简单 | 数组、双指针 | [java](solutions/0027-remove-element/) |
| 28 | [找出字符串中第一个匹配项的下标](solutions/0028-find-the-index-of-the-first-occurrence-in-a-string/) | 简单 | 双指针、字符串、字符串匹配、KMP 算法、Boyer–Moore 算法、扩展 KMP | [java](solutions/0028-find-the-index-of-the-first-occurrence-in-a-string/) |
| 31 | [下一个排列](solutions/0031-next-permutation/) | 中等 | 数组、双指针 | [java](solutions/0031-next-permutation/) |
| 33 | [搜索旋转排序数组](solutions/0033-search-in-rotated-sorted-array/) | 中等 | 数组、二分查找 | [java](solutions/0033-search-in-rotated-sorted-array/) |
| 34 | [在排序数组中查找元素的第一个和最后一个位置](solutions/0034-find-first-and-last-position-of-element-in-sorted-array/) | 中等 | 数组、二分查找 | [java](solutions/0034-find-first-and-last-position-of-element-in-sorted-array/) |
| 35 | [搜索插入位置](solutions/0035-search-insert-position/) | 简单 | 数组、二分查找 | [java](solutions/0035-search-insert-position/) |
| 41 | [缺失的第一个正数](solutions/0041-first-missing-positive/) | 困难 | 数组、哈希表 | [java](solutions/0041-first-missing-positive/) |
| 45 | [跳跃游戏 II](solutions/0045-jump-game-ii/) | 中等 | 贪心、数组、动态规划 | [java](solutions/0045-jump-game-ii/) |
| 55 | [跳跃游戏](solutions/0055-jump-game/) | 中等 | 贪心、数组、动态规划 | [java](solutions/0055-jump-game/) |
| 61 | [旋转链表](solutions/0061-rotate-list/) | 中等 | 链表、双指针 | [java](solutions/0061-rotate-list/) |
| 69 | [x 的平方根 ](solutions/0069-sqrtx/) | 简单 | 数学、二分查找、牛顿迭代法 | [java](solutions/0069-sqrtx/) |
| 74 | [搜索二维矩阵](solutions/0074-search-a-2d-matrix/) | 中等 | 数组、二分查找、矩阵 | [java](solutions/0074-search-a-2d-matrix/) |
| 80 | [删除有序数组中的重复项 II](solutions/0080-remove-duplicates-from-sorted-array-ii/) | 中等 | 数组、双指针 | [java](solutions/0080-remove-duplicates-from-sorted-array-ii/) |
| 82 | [删除排序链表中的重复元素 II](solutions/0082-remove-duplicates-from-sorted-list-ii/) | 中等 | 链表、双指针 | [java](solutions/0082-remove-duplicates-from-sorted-list-ii/) |
| 83 | [删除排序链表中的重复元素](solutions/0083-remove-duplicates-from-sorted-list/) | 简单 | 链表 | [java](solutions/0083-remove-duplicates-from-sorted-list/) |
| 86 | [分隔链表](solutions/0086-partition-list/) | 中等 | 链表、双指针 | [java](solutions/0086-partition-list/) |
| 88 | [合并两个有序数组](solutions/0088-merge-sorted-array/) | 简单 | 数组、双指针、排序 | [java](solutions/0088-merge-sorted-array/) |
| 92 | [反转链表 II](solutions/0092-reverse-linked-list-ii/) | 中等 | 链表 | [java](solutions/0092-reverse-linked-list-ii/) |
| 94 | [二叉树的中序遍历](solutions/0094-binary-tree-inorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0094-binary-tree-inorder-traversal/) |
| 104 | [二叉树的最大深度](solutions/0104-maximum-depth-of-binary-tree/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0104-maximum-depth-of-binary-tree/) |
| 111 | [二叉树的最小深度](solutions/0111-minimum-depth-of-binary-tree/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [python3](solutions/0111-minimum-depth-of-binary-tree/) |
| 112 | [路径总和](solutions/0112-path-sum/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0112-path-sum/) |
| 122 | [买卖股票的最佳时机 II](solutions/0122-best-time-to-buy-and-sell-stock-ii/) | 中等 | 贪心、数组、动态规划 | [java](solutions/0122-best-time-to-buy-and-sell-stock-ii/) |
| 125 | [验证回文串](solutions/0125-valid-palindrome/) | 简单 | 双指针、字符串 | [java](solutions/0125-valid-palindrome/) |
| 129 | [求根节点到叶节点数字之和](solutions/0129-sum-root-to-leaf-numbers/) | 中等 | 树、深度优先搜索、二叉树 | [java](solutions/0129-sum-root-to-leaf-numbers/) |
| 134 | [加油站](solutions/0134-gas-station/) | 中等 | 贪心、数组 | [java](solutions/0134-gas-station/) |
| 135 | [分发糖果](solutions/0135-candy/) | 困难 | 贪心、数组 | [java](solutions/0135-candy/) |
| 141 | [环形链表](solutions/0141-linked-list-cycle/) | 简单 | 哈希表、链表、双指针、Floyd 判圈算法 | [java](solutions/0141-linked-list-cycle/) |
| 142 | [环形链表 II](solutions/0142-linked-list-cycle-ii/) | 中等 | 哈希表、链表、双指针、Floyd 判圈算法 | [java](solutions/0142-linked-list-cycle-ii/) |
| 143 | [重排链表](solutions/0143-reorder-list/) | 中等 | 栈、递归、链表、双指针 | [java](solutions/0143-reorder-list/) |
| 144 | [二叉树的前序遍历](solutions/0144-binary-tree-preorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0144-binary-tree-preorder-traversal/) |
| 145 | [二叉树的后序遍历](solutions/0145-binary-tree-postorder-traversal/) | 简单 | 栈、树、深度优先搜索、二叉树 | [java](solutions/0145-binary-tree-postorder-traversal/) |
| 147 | [对链表进行插入排序](solutions/0147-insertion-sort-list/) | 中等 | 链表、排序 | [java](solutions/0147-insertion-sort-list/) |
| 148 | [排序链表](solutions/0148-sort-list/) | 中等 | 链表、双指针、分治、排序、归并排序 | [java](solutions/0148-sort-list/) |
| 151 | [反转字符串中的单词](solutions/0151-reverse-words-in-a-string/) | 中等 | 双指针、字符串 | [java](solutions/0151-reverse-words-in-a-string/) |
| 160 | [相交链表](solutions/0160-intersection-of-two-linked-lists/) | 简单 | 哈希表、链表、双指针 | [java](solutions/0160-intersection-of-two-linked-lists/) |
| 162 | [寻找峰值](solutions/0162-find-peak-element/) | 中等 | 数组、二分查找 | [java](solutions/0162-find-peak-element/) |
| 175 | [组合两个表](solutions/0175-combine-two-tables/) | 简单 | 数据库 | [mysql](solutions/0175-combine-two-tables/) |
| 176 | [第二高的薪水](solutions/0176-second-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0176-second-highest-salary/) |
| 177 | [第N高的薪水](solutions/0177-nth-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0177-nth-highest-salary/) |
| 178 | [分数排名](solutions/0178-rank-scores/) | 中等 | 数据库 | [mysql](solutions/0178-rank-scores/) |
| 180 | [连续出现的数字](solutions/0180-consecutive-numbers/) | 中等 | 数据库 | [mysql](solutions/0180-consecutive-numbers/) |
| 181 | [超过经理收入的员工](solutions/0181-employees-earning-more-than-their-managers/) | 简单 | 数据库 | [mysql](solutions/0181-employees-earning-more-than-their-managers/) |
| 182 | [查找重复的电子邮箱](solutions/0182-duplicate-emails/) | 简单 | 数据库 | [mysql](solutions/0182-duplicate-emails/) |
| 183 | [从不订购的客户](solutions/0183-customers-who-never-order/) | 简单 | 数据库 | [mysql](solutions/0183-customers-who-never-order/) |
| 184 | [部门工资最高的员工](solutions/0184-department-highest-salary/) | 中等 | 数据库 | [mysql](solutions/0184-department-highest-salary/) |
| 185 | [部门工资前三高的所有员工](solutions/0185-department-top-three-salaries/) | 困难 | 数据库 | [mysql](solutions/0185-department-top-three-salaries/) |
| 187 | [重复的DNA序列](solutions/0187-repeated-dna-sequences/) | 中等 | 位运算、哈希表、字符串、滑动窗口、哈希函数、滚动哈希、Boyer–Moore 算法、扩展 KMP | [java](solutions/0187-repeated-dna-sequences/) |
| 196 | [删除重复的电子邮箱](solutions/0196-delete-duplicate-emails/) | 简单 | 数据库 | [mysql](solutions/0196-delete-duplicate-emails/) |
| 197 | [上升的温度](solutions/0197-rising-temperature/) | 简单 | 数据库 | [mysql](solutions/0197-rising-temperature/) |
| 199 | [二叉树的右视图](solutions/0199-binary-tree-right-side-view/) | 中等 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0199-binary-tree-right-side-view/) |
| 202 | [快乐数](solutions/0202-happy-number/) | 简单 | 哈希表、数学、双指针、Floyd 判圈算法 | [java](solutions/0202-happy-number/) |
| 203 | [移除链表元素](solutions/0203-remove-linked-list-elements/) | 简单 | 递归、链表 | [java](solutions/0203-remove-linked-list-elements/) |
| 206 | [反转链表](solutions/0206-reverse-linked-list/) | 简单 | 递归、链表 | [java](solutions/0206-reverse-linked-list/) |
| 215 | [数组中的第K个最大元素](solutions/0215-kth-largest-element-in-an-array/) | 中等 | 数组、分治、快速选择、排序、堆（优先队列） | [java](solutions/0215-kth-largest-element-in-an-array/) |
| 219 | [存在重复元素 II](solutions/0219-contains-duplicate-ii/) | 简单 | 数组、哈希表、滑动窗口 | [java](solutions/0219-contains-duplicate-ii/) |
| 222 | [完全二叉树的节点个数](solutions/0222-count-complete-tree-nodes/) | 中等 | 位运算、树、二分查找、二叉树 | [java](solutions/0222-count-complete-tree-nodes/) |
| 234 | [回文链表](solutions/0234-palindrome-linked-list/) | 简单 | 栈、递归、链表、双指针 | [java](solutions/0234-palindrome-linked-list/) |
| 237 | [删除链表中的节点](solutions/0237-delete-node-in-a-linked-list/) | 中等 | 链表 | [java](solutions/0237-delete-node-in-a-linked-list/) |
| 242 | [有效的字母异位词](solutions/0242-valid-anagram/) | 简单 | 哈希表、字符串、排序 | [java](solutions/0242-valid-anagram/) |
| 262 | [行程和用户](solutions/0262-trips-and-users/) | 困难 | 数据库 | [mysql](solutions/0262-trips-and-users/) |
| 268 | [丢失的数字](solutions/0268-missing-number/) | 简单 | 位运算、数组、哈希表、数学、二分查找、排序 | [java](solutions/0268-missing-number/) |
| 278 | [第一个错误的版本](solutions/0278-first-bad-version/) | 简单 | 二分查找、交互 | [java](solutions/0278-first-bad-version/) |
| 283 | [移动零](solutions/0283-move-zeroes/) | 简单 | 数组、双指针 | [java](solutions/0283-move-zeroes/) |
| 324 | [摆动排序 II](solutions/0324-wiggle-sort-ii/) | 中等 | 贪心、数组、分治、快速选择、排序 | [java](solutions/0324-wiggle-sort-ii/) |
| 328 | [奇偶链表](solutions/0328-odd-even-linked-list/) | 中等 | 链表 | [java](solutions/0328-odd-even-linked-list/) |
| 344 | [反转字符串](solutions/0344-reverse-string/) | 简单 | 双指针、字符串 | [java](solutions/0344-reverse-string/) |
| 345 | [反转字符串中的元音字母](solutions/0345-reverse-vowels-of-a-string/) | 简单 | 双指针、字符串 | [java](solutions/0345-reverse-vowels-of-a-string/) |
| 349 | [两个数组的交集](solutions/0349-intersection-of-two-arrays/) | 简单 | 数组、哈希表、双指针、二分查找、排序 | [java](solutions/0349-intersection-of-two-arrays/) |
| 367 | [有效的完全平方数](solutions/0367-valid-perfect-square/) | 简单 | 数学、二分查找 | [java](solutions/0367-valid-perfect-square/) |
| 374 | [猜数字大小](solutions/0374-guess-number-higher-or-lower/) | 简单 | 二分查找、交互 | [java](solutions/0374-guess-number-higher-or-lower/) |
| 376 | [摆动序列](solutions/0376-wiggle-subsequence/) | 中等 | 贪心、数组、动态规划 | [java](solutions/0376-wiggle-subsequence/) |
| 392 | [判断子序列](solutions/0392-is-subsequence/) | 简单 | 双指针、字符串、动态规划 | [java](solutions/0392-is-subsequence/) |
| 404 | [左叶子之和](solutions/0404-sum-of-left-leaves/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/0404-sum-of-left-leaves/) |
| 406 | [根据身高重建队列](solutions/0406-queue-reconstruction-by-height/) | 中等 | 树状数组、线段树、数组、排序 | [java](solutions/0406-queue-reconstruction-by-height/) |
| 441 | [排列硬币](solutions/0441-arranging-coins/) | 简单 | 数学、二分查找 | [java](solutions/0441-arranging-coins/) |
| 445 | [两数相加 II](solutions/0445-add-two-numbers-ii/) | 中等 | 栈、链表、数学 | [java](solutions/0445-add-two-numbers-ii/) |
| 451 | [根据字符出现频率排序](solutions/0451-sort-characters-by-frequency/) | 中等 | 哈希表、字符串、桶排序、计数、排序、堆（优先队列） | [java](solutions/0451-sort-characters-by-frequency/) |
| 452 | [用最少数量的箭引爆气球](solutions/0452-minimum-number-of-arrows-to-burst-balloons/) | 中等 | 贪心、数组、排序 | [java](solutions/0452-minimum-number-of-arrows-to-burst-balloons/) |
| 455 | [分发饼干](solutions/0455-assign-cookies/) | 简单 | 贪心、数组、双指针、排序、快速排序 | [java](solutions/0455-assign-cookies/) |
| 496 | [下一个更大元素 I](solutions/0496-next-greater-element-i/) | 简单 | 栈、数组、哈希表、单调栈 | [java](solutions/0496-next-greater-element-i/) |
| 506 | [相对名次](solutions/0506-relative-ranks/) | 简单 | 数组、排序、堆（优先队列） | [java](solutions/0506-relative-ranks/) |
| 511 | [游戏玩法分析 I](solutions/0511-game-play-analysis-i/) | 简单 | 数据库 | [mysql](solutions/0511-game-play-analysis-i/) |
| 539 | [最小时间差](solutions/0539-minimum-time-difference/) | 中等 | 数组、数学、字符串、排序 | [java](solutions/0539-minimum-time-difference/) |
| 541 | [反转字符串 II](solutions/0541-reverse-string-ii/) | 简单 | 双指针、字符串 | [java](solutions/0541-reverse-string-ii/) |
| 550 | [游戏玩法分析 IV](solutions/0550-game-play-analysis-iv/) | 中等 | 数据库 | [mysql](solutions/0550-game-play-analysis-iv/) |
| 557 | [反转字符串中的单词 III](solutions/0557-reverse-words-in-a-string-iii/) | 简单 | 双指针、字符串 | [java](solutions/0557-reverse-words-in-a-string-iii/) |
| 570 | [至少有5名直接下属的经理](solutions/0570-managers-with-at-least-5-direct-reports/) | 中等 | 数据库 | [mysql](solutions/0570-managers-with-at-least-5-direct-reports/) |
| 577 | [员工奖金](solutions/0577-employee-bonus/) | 简单 | 数据库 | [mysql](solutions/0577-employee-bonus/) |
| 584 | [寻找用户推荐人](solutions/0584-find-customer-referee/) | 简单 | 数据库 | [mysql](solutions/0584-find-customer-referee/) |
| 585 | [2016年的投资](solutions/0585-investments-in-2016/) | 中等 | 数据库 | [mysql](solutions/0585-investments-in-2016/) |
| 586 | [订单最多的客户](solutions/0586-customer-placing-the-largest-number-of-orders/) | 简单 | 数据库 | [mysql](solutions/0586-customer-placing-the-largest-number-of-orders/) |
| 594 | [最长和谐子序列](solutions/0594-longest-harmonious-subsequence/) | 简单 | 数组、哈希表、计数、排序、滑动窗口 | [java](solutions/0594-longest-harmonious-subsequence/) |
| 595 | [大的国家](solutions/0595-big-countries/) | 简单 | 数据库 | [mysql](solutions/0595-big-countries/) |
| 596 | [至少 5 名学生的课](solutions/0596-classes-with-at-least-5-students/) | 简单 | 数据库 | [mysql](solutions/0596-classes-with-at-least-5-students/) |
| 601 | [体育馆的人流量](solutions/0601-human-traffic-of-stadium/) | 困难 | 数据库 | [mysql](solutions/0601-human-traffic-of-stadium/) |
| 602 | [好友申请 II ：谁有最多的好友](solutions/0602-friend-requests-ii-who-has-the-most-friends/) | 中等 | 数据库 | [mysql](solutions/0602-friend-requests-ii-who-has-the-most-friends/) |
| 607 | [销售员](solutions/0607-sales-person/) | 简单 | 数据库 | [mysql](solutions/0607-sales-person/) |
| 608 | [树节点](solutions/0608-tree-node/) | 中等 | 数据库 | [mysql](solutions/0608-tree-node/) |
| 610 | [判断三角形](solutions/0610-triangle-judgement/) | 简单 | 数据库 | [mysql](solutions/0610-triangle-judgement/) |
| 619 | [只出现一次的最大数字](solutions/0619-biggest-single-number/) | 简单 | 数据库 | [mysql](solutions/0619-biggest-single-number/) |
| 620 | [有趣的电影](solutions/0620-not-boring-movies/) | 简单 | 数据库 | [mysql](solutions/0620-not-boring-movies/) |
| 626 | [换座位](solutions/0626-exchange-seats/) | 中等 | 数据库 | [mysql](solutions/0626-exchange-seats/) |
| 627 | [变更性别](solutions/0627-swap-sex-of-employees/) | 简单 | 数据库 | [mysql](solutions/0627-swap-sex-of-employees/) |
| 643 | [子数组最大平均数 I](solutions/0643-maximum-average-subarray-i/) | 简单 | 数组、滑动窗口 | [java](solutions/0643-maximum-average-subarray-i/) |
| 645 | [错误的集合](solutions/0645-set-mismatch/) | 简单 | 位运算、数组、哈希表、排序 | [java](solutions/0645-set-mismatch/) |
| 653 | [两数之和 IV - 输入二叉搜索树](solutions/0653-two-sum-iv-input-is-a-bst/) | 简单 | 树、深度优先搜索、广度优先搜索、二叉搜索树、哈希表、双指针、二叉树 | [java](solutions/0653-two-sum-iv-input-is-a-bst/) |
| 671 | [二叉树中第二小的节点](solutions/0671-second-minimum-node-in-a-binary-tree/) | 简单 | 树、深度优先搜索、二叉树 | [java](solutions/0671-second-minimum-node-in-a-binary-tree/) |
| 692 | [前K个高频单词](solutions/0692-top-k-frequent-words/) | 中等 | 字典树、数组、哈希表、字符串、桶排序、计数、排序、堆（优先队列） | [java](solutions/0692-top-k-frequent-words/) |
| 714 | [买卖股票的最佳时机含手续费](solutions/0714-best-time-to-buy-and-sell-stock-with-transaction-fee/) | 中等 | 贪心、数组、动态规划 | [java](solutions/0714-best-time-to-buy-and-sell-stock-with-transaction-fee/) |
| 791 | [自定义字符串排序](solutions/0791-custom-sort-string/) | 中等 | 哈希表、字符串、排序 | [java](solutions/0791-custom-sort-string/) |
| 817 | [链表组件](solutions/0817-linked-list-components/) | 中等 | 数组、哈希表、链表 | [java](solutions/0817-linked-list-components/) |
| 869 | [重新排序得到 2 的幂](solutions/0869-reordered-power-of-2/) | 中等 | 哈希表、数学、计数、枚举、排序 | [java](solutions/0869-reordered-power-of-2/) |
| 872 | [叶子相似的树](solutions/0872-leaf-similar-trees/) | 简单 | 树、深度优先搜索、二叉树 | [java](solutions/0872-leaf-similar-trees/) |
| 876 | [链表的中间结点](solutions/0876-middle-of-the-linked-list/) | 简单 | 链表、双指针 | [java](solutions/0876-middle-of-the-linked-list/) |
| 973 | [最接近原点的 K 个点](solutions/0973-k-closest-points-to-origin/) | 中等 | 几何、数组、数学、分治、快速选择、排序、堆（优先队列）、K-D Tree | [java](solutions/0973-k-closest-points-to-origin/) |
| 976 | [三角形的最大周长](solutions/0976-largest-perimeter-triangle/) | 简单 | 贪心、数组、数学、多边形、排序、快速排序 | [java](solutions/0976-largest-perimeter-triangle/) |
| 1005 | [K 次取反后最大化的数组和](solutions/1005-maximize-sum-of-array-after-k-negations/) | 简单 | 贪心、数组、排序 | [java](solutions/1005-maximize-sum-of-array-after-k-negations/) |
| 1019 | [链表中的下一个更大节点](solutions/1019-next-greater-node-in-linked-list/) | 中等 | 栈、数组、链表、单调栈 | [java](solutions/1019-next-greater-node-in-linked-list/) |
| 1045 | [买下所有产品的客户](solutions/1045-customers-who-bought-all-products/) | 中等 | 数据库 | [mysql](solutions/1045-customers-who-bought-all-products/) |
| 1050 | [合作过至少三次的演员和导演](solutions/1050-actors-and-directors-who-cooperated-at-least-three-times/) | 简单 | 数据库 | [mysql](solutions/1050-actors-and-directors-who-cooperated-at-least-three-times/) |
| 1068 | [产品销售分析 I](solutions/1068-product-sales-analysis-i/) | 简单 | 数据库 | [mysql](solutions/1068-product-sales-analysis-i/) |
| 1070 | [产品销售分析 III](solutions/1070-product-sales-analysis-iii/) | 中等 | 数据库 | [mysql](solutions/1070-product-sales-analysis-iii/) |
| 1075 | [项目员工 I](solutions/1075-project-employees-i/) | 简单 | 数据库 | [mysql](solutions/1075-project-employees-i/) |
| 1084 | [销售分析 III](solutions/1084-sales-analysis-iii/) | 简单 | 数据库 | [mysql](solutions/1084-sales-analysis-iii/) |
| 1141 | [查询近 30 天活跃用户数 I](solutions/1141-user-activity-for-the-past-30-days-i/) | 简单 | 数据库 | [mysql](solutions/1141-user-activity-for-the-past-30-days-i/) |
| 1148 | [文章浏览 I](solutions/1148-article-views-i/) | 简单 | 数据库 | [mysql](solutions/1148-article-views-i/) |
| 1158 | [市场分析 I](solutions/1158-market-analysis-i/) | 中等 | 数据库 | [mysql](solutions/1158-market-analysis-i/) |
| 1164 | [指定日期的产品价格](solutions/1164-product-price-at-a-given-date/) | 中等 | 数据库 | [mysql](solutions/1164-product-price-at-a-given-date/) |
| 1174 | [即时食物配送 II](solutions/1174-immediate-food-delivery-ii/) | 中等 | 数据库 | [mysql](solutions/1174-immediate-food-delivery-ii/) |
| 1179 | [重新格式化部门表](solutions/1179-reformat-department-table/) | 简单 | 数据库 | [mysql](solutions/1179-reformat-department-table/) |
| 1193 | [每月交易 I](solutions/1193-monthly-transactions-i/) | 中等 | 数据库 | [mysql](solutions/1193-monthly-transactions-i/) |
| 1200 | [最小绝对差](solutions/1200-minimum-absolute-difference/) | 简单 | 数组、排序 | [java](solutions/1200-minimum-absolute-difference/) |
| 1204 | [最后一个能进入巴士的人](solutions/1204-last-person-to-fit-in-the-bus/) | 中等 | 数据库 | [mysql](solutions/1204-last-person-to-fit-in-the-bus/) |
| 1211 | [查询结果的质量和占比](solutions/1211-queries-quality-and-percentage/) | 简单 | 数据库 | [mysql](solutions/1211-queries-quality-and-percentage/) |
| 1251 | [平均售价](solutions/1251-average-selling-price/) | 简单 | 数据库 | [mysql](solutions/1251-average-selling-price/) |
| 1280 | [学生们参加各科测试的次数](solutions/1280-students-and-examinations/) | 简单 | 数据库 | [mysql](solutions/1280-students-and-examinations/) |
| 1290 | [二进制链表转整数](solutions/1290-convert-binary-number-in-a-linked-list-to-integer/) | 简单 | 链表、数学 | [java](solutions/1290-convert-binary-number-in-a-linked-list-to-integer/) |
| 1321 | [餐馆营业额变化增长](solutions/1321-restaurant-growth/) | 中等 | 数据库 | [mysql](solutions/1321-restaurant-growth/) |
| 1327 | [列出指定时间段内所有的下单产品](solutions/1327-list-the-products-ordered-in-a-period/) | 简单 | 数据库 | [mysql](solutions/1327-list-the-products-ordered-in-a-period/) |
| 1331 | [数组序号转换](solutions/1331-rank-transform-of-an-array/) | 简单 | 数组、哈希表、排序 | [java](solutions/1331-rank-transform-of-an-array/) |
| 1338 | [数组大小减半](solutions/1338-reduce-array-size-to-the-half/) | 中等 | 贪心、数组、哈希表、排序、堆（优先队列） | [java](solutions/1338-reduce-array-size-to-the-half/) |
| 1341 | [电影评分](solutions/1341-movie-rating/) | 中等 | 数据库 | [mysql](solutions/1341-movie-rating/) |
| 1343 | [大小为 K 且平均值大于等于阈值的子数组数目](solutions/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | 中等 | 数组、滑动窗口 | [java](solutions/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) |
| 1356 | [根据数字二进制下 1 的数目排序](solutions/1356-sort-integers-by-the-number-of-1-bits/) | 简单 | 位运算、数组、计数、排序 | [java](solutions/1356-sort-integers-by-the-number-of-1-bits/) |
| 1378 | [使用唯一标识码替换员工ID](solutions/1378-replace-employee-id-with-the-unique-identifier/) | 简单 | 数据库 | [mysql](solutions/1378-replace-employee-id-with-the-unique-identifier/) |
| 1393 | [股票的资本损益](solutions/1393-capital-gainloss/) | 中等 | 数据库 | [mysql](solutions/1393-capital-gainloss/) |
| 1403 | [非递增顺序的最小子序列](solutions/1403-minimum-subsequence-in-non-increasing-order/) | 简单 | 贪心、数组、排序 | [java](solutions/1403-minimum-subsequence-in-non-increasing-order/) |
| 1407 | [排名靠前的旅行者](solutions/1407-top-travellers/) | 简单 | 数据库 | [mysql](solutions/1407-top-travellers/) |
| 1448 | [统计二叉树中好节点的数目](solutions/1448-count-good-nodes-in-binary-tree/) | 中等 | 树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/1448-count-good-nodes-in-binary-tree/) |
| 1456 | [定长子串中元音的最大数目](solutions/1456-maximum-number-of-vowels-in-a-substring-of-given-length/) | 中等 | 字符串、滑动窗口 | [java](solutions/1456-maximum-number-of-vowels-in-a-substring-of-given-length/) |
| 1457 | [二叉树中的伪回文路径](solutions/1457-pseudo-palindromic-paths-in-a-binary-tree/) | 中等 | 位运算、树、深度优先搜索、广度优先搜索、二叉树 | [java](solutions/1457-pseudo-palindromic-paths-in-a-binary-tree/) |
| 1460 | [通过翻转子数组使两个数组相等](solutions/1460-make-two-arrays-equal-by-reversing-subarrays/) | 简单 | 数组、哈希表、排序 | [java](solutions/1460-make-two-arrays-equal-by-reversing-subarrays/) |
| 1484 | [按日期分组销售产品](solutions/1484-group-sold-products-by-the-date/) | 简单 | 数据库 | [mysql](solutions/1484-group-sold-products-by-the-date/) |
| 1517 | [查找拥有有效邮箱的用户](solutions/1517-find-users-with-valid-e-mails/) | 简单 | 数据库 | [mysql](solutions/1517-find-users-with-valid-e-mails/) |
| 1527 | [患某种疾病的患者](solutions/1527-patients-with-a-condition/) | 简单 | 数据库 | [mysql](solutions/1527-patients-with-a-condition/) |
| 1561 | [你可以获得的最大硬币数目](solutions/1561-maximum-number-of-coins-you-can-get/) | 中等 | 贪心、数组、数学、博弈、排序 | [java](solutions/1561-maximum-number-of-coins-you-can-get/) |
| 1581 | [进店却未进行过交易的顾客](solutions/1581-customer-who-visited-but-did-not-make-any-transactions/) | 简单 | 数据库 | [mysql](solutions/1581-customer-who-visited-but-did-not-make-any-transactions/) |
| 1587 | [银行账户概要 II](solutions/1587-bank-account-summary-ii/) | 简单 | 数据库 | [mysql](solutions/1587-bank-account-summary-ii/) |
| 1633 | [各赛事的用户注册率](solutions/1633-percentage-of-users-attended-a-contest/) | 简单 | 数据库 | [mysql](solutions/1633-percentage-of-users-attended-a-contest/) |
| 1637 | [两点之间不包含任何点的最宽垂直区域](solutions/1637-widest-vertical-area-between-two-points-containing-no-points/) | 简单 | 数组、排序 | [java](solutions/1637-widest-vertical-area-between-two-points-containing-no-points/) |
| 1652 | [拆炸弹](solutions/1652-defuse-the-bomb/) | 简单 | 数组、滑动窗口 | [java](solutions/1652-defuse-the-bomb/) |
| 1661 | [每台机器的进程平均运行时间](solutions/1661-average-time-of-process-per-machine/) | 简单 | 数据库 | [mysql](solutions/1661-average-time-of-process-per-machine/) |
| 1667 | [修复表中的名字](solutions/1667-fix-names-in-a-table/) | 简单 | 数据库 | [mysql](solutions/1667-fix-names-in-a-table/) |
| 1669 | [合并两个链表](solutions/1669-merge-in-between-linked-lists/) | 中等 | 链表 | [java](solutions/1669-merge-in-between-linked-lists/) |
| 1683 | [无效的推文](solutions/1683-invalid-tweets/) | 简单 | 数据库 | [mysql](solutions/1683-invalid-tweets/) |
| 1693 | [每天的领导和合伙人](solutions/1693-daily-leads-and-partners/) | 简单 | 数据库 | [mysql](solutions/1693-daily-leads-and-partners/) |
| 1710 | [卡车上的最大单元数](solutions/1710-maximum-units-on-a-truck/) | 简单 | 贪心、数组、排序 | [java](solutions/1710-maximum-units-on-a-truck/) |
| 1721 | [交换链表中的节点](solutions/1721-swapping-nodes-in-a-linked-list/) | 中等 | 链表、双指针 | [java](solutions/1721-swapping-nodes-in-a-linked-list/) |
| 1729 | [求关注者的数量](solutions/1729-find-followers-count/) | 简单 | 数据库 | [mysql](solutions/1729-find-followers-count/) |
| 1731 | [每位经理的下属员工数量](solutions/1731-the-number-of-employees-which-report-to-each-employee/) | 简单 | 数据库 | [mysql](solutions/1731-the-number-of-employees-which-report-to-each-employee/) |
| 1741 | [查找每个员工花费的总时间](solutions/1741-find-total-time-spent-by-each-employee/) | 简单 | 数据库 | [mysql](solutions/1741-find-total-time-spent-by-each-employee/) |
| 1757 | [可回收且低脂的产品](solutions/1757-recyclable-and-low-fat-products/) | 简单 | 数据库 | [mysql](solutions/1757-recyclable-and-low-fat-products/) |
| 1789 | [员工的直属部门](solutions/1789-primary-department-for-each-employee/) | 简单 | 数据库 | [mysql](solutions/1789-primary-department-for-each-employee/) |
| 1795 | [每个产品在不同商店的价格](solutions/1795-rearrange-products-table/) | 简单 | 数据库 | [mysql](solutions/1795-rearrange-products-table/) |
| 1812 | [判断国际象棋棋盘中一个格子的颜色](solutions/1812-determine-color-of-a-chessboard-square/) | 简单 | 数学、字符串 | [java](solutions/1812-determine-color-of-a-chessboard-square/) |
| 1846 | [减小和重新排列数组后的最大元素](solutions/1846-maximum-element-after-decreasing-and-rearranging/) | 中等 | 贪心、数组、排序 | [java](solutions/1846-maximum-element-after-decreasing-and-rearranging/) |
| 1873 | [计算特殊奖金](solutions/1873-calculate-special-bonus/) | 简单 | 数据库 | [mysql](solutions/1873-calculate-special-bonus/) |
| 1877 | [数组中最大数对和的最小值](solutions/1877-minimize-maximum-pair-sum-in-array/) | 中等 | 贪心、数组、双指针、排序 | [java](solutions/1877-minimize-maximum-pair-sum-in-array/) |
| 1890 | [2020年最后一次登录](solutions/1890-the-latest-login-in-2020/) | 简单 | 数据库 | [mysql](solutions/1890-the-latest-login-in-2020/) |
| 1907 | [按分类统计薪水](solutions/1907-count-salary-categories/) | 中等 | 数据库 | [mysql](solutions/1907-count-salary-categories/) |
| 1934 | [确认率](solutions/1934-confirmation-rate/) | 中等 | 数据库 | [mysql](solutions/1934-confirmation-rate/) |
| 1965 | [丢失信息的雇员](solutions/1965-employees-with-missing-information/) | 简单 | 数据库 | [mysql](solutions/1965-employees-with-missing-information/) |
| 1978 | [上级经理已离职的公司员工](solutions/1978-employees-whose-manager-left-the-company/) | 简单 | 数据库 | [mysql](solutions/1978-employees-whose-manager-left-the-company/) |
| 2037 | [使每位学生都有座位的最少移动次数](solutions/2037-minimum-number-of-moves-to-seat-everyone/) | 简单 | 贪心、数组、计数排序、排序 | [java](solutions/2037-minimum-number-of-moves-to-seat-everyone/) |
| 2053 | [数组中第 K 个独一无二的字符串](solutions/2053-kth-distinct-string-in-an-array/) | 简单 | 数组、哈希表、字符串、计数 | [java](solutions/2053-kth-distinct-string-in-an-array/) |
| 2058 | [找出临界点之间的最小和最大距离](solutions/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) | 中等 | 链表 | [java](solutions/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) |
| 2074 | [反转偶数长度组的节点](solutions/2074-reverse-nodes-in-even-length-groups/) | 中等 | 链表 | [java](solutions/2074-reverse-nodes-in-even-length-groups/) |
| 2089 | [找出数组排序后的目标下标](solutions/2089-find-target-indices-after-sorting-array/) | 简单 | 数组、二分查找、排序 | [java](solutions/2089-find-target-indices-after-sorting-array/) |
| 2090 | [半径为 k 的子数组平均值](solutions/2090-k-radius-subarray-averages/) | 中等 | 数组、滑动窗口 | [java](solutions/2090-k-radius-subarray-averages/) |
| 2095 | [删除链表的中间节点](solutions/2095-delete-the-middle-node-of-a-linked-list/) | 中等 | 链表、双指针 | [java](solutions/2095-delete-the-middle-node-of-a-linked-list/) |
| 2130 | [链表最大孪生和](solutions/2130-maximum-twin-sum-of-a-linked-list/) | 中等 | 栈、链表、双指针 | [java](solutions/2130-maximum-twin-sum-of-a-linked-list/) |
| 2181 | [合并零之间的节点](solutions/2181-merge-nodes-in-between-zeros/) | 中等 | 链表、模拟 | [java](solutions/2181-merge-nodes-in-between-zeros/) |
| 2356 | [每位教师所教授的科目种类的数量](solutions/2356-number-of-unique-subjects-taught-by-each-teacher/) | 简单 | 数据库 | [mysql](solutions/2356-number-of-unique-subjects-taught-by-each-teacher/) |
| 2487 | [从链表中移除节点](solutions/2487-remove-nodes-from-linked-list/) | 中等 | 栈、递归、链表、单调栈 | [java](solutions/2487-remove-nodes-from-linked-list/) |
| 2807 | [在链表中插入最大公约数](solutions/2807-insert-greatest-common-divisors-in-linked-list/) | 中等 | 链表、数学、数论 | [java](solutions/2807-insert-greatest-common-divisors-in-linked-list/) |
| 2816 | [翻倍以链表形式表示的数字](solutions/2816-double-a-number-represented-as-a-linked-list/) | 中等 | 栈、链表、数学 | [java](solutions/2816-double-a-number-represented-as-a-linked-list/) |
| 3095 | [或值至少为 K 的最短子数组 I](solutions/3095-shortest-subarray-with-or-at-least-k-i/) | 简单 | 位运算、数组、滑动窗口 | [java](solutions/3095-shortest-subarray-with-or-at-least-k-i/) |
| 3096 | [得到更多分数的最少关卡数目](solutions/3096-minimum-levels-to-gain-more-points/) | 中等 | 数组、前缀和 | [java](solutions/3096-minimum-levels-to-gain-more-points/) |
| 3158 | [求出出现两次数字的 XOR 值](solutions/3158-find-the-xor-of-numbers-which-appear-twice/) | 简单 | 位运算、数组、哈希表 | [java](solutions/3158-find-the-xor-of-numbers-which-appear-twice/) |
| 3206 | [交替组 I](solutions/3206-alternating-groups-i/) | 简单 | 数组、滑动窗口 | [java](solutions/3206-alternating-groups-i/) |
| 3208 | [交替组 II](solutions/3208-alternating-groups-ii/) | 中等 | 数组、滑动窗口 | [java](solutions/3208-alternating-groups-ii/) |
| 3217 | [从链表中移除在数组中存在的节点](solutions/3217-delete-nodes-from-linked-list-present-in-array/) | 中等 | 数组、哈希表、链表 | [java](solutions/3217-delete-nodes-from-linked-list-present-in-array/) |
| 3220 | [奇数和偶数交易](solutions/3220-odd-and-even-transactions/) | 中等 | 数据库 | [mysql](solutions/3220-odd-and-even-transactions/) |
| 3233 | [统计不是特殊数字的数字数量](solutions/3233-find-the-count-of-numbers-which-are-not-special/) | 中等 | 数组、数学、数论 | [java](solutions/3233-find-the-count-of-numbers-which-are-not-special/) |
| 3239 | [最少翻转次数使二进制矩阵回文 I](solutions/3239-minimum-number-of-flips-to-make-binary-grid-palindromic-i/) | 中等 | 数组、双指针、矩阵 | [java](solutions/3239-minimum-number-of-flips-to-make-binary-grid-palindromic-i/) |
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
