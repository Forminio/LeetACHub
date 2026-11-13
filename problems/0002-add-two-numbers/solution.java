/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode cur1 = l1;
        ListNode cur2 = l2;
        ListNode res = new ListNode();
        ListNode head = res;
        int p = 0, num = 0;
        while (cur1 != null || cur2 != null || p != 0) {
            if (cur1 != null && cur2 != null)
                num = cur1.val + cur2.val + p;
            else if (cur1 != null || cur2 != null)
                num = (cur1 == null ? cur2.val : cur1.val) + p;
            else
                num = p;
            int tmp = num / 10;
            res.next = new ListNode(num % 10);
            if (tmp > 0)
                p = tmp;
            else
                p = 0;
            res = res.next;
            cur1 = cur1 == null ? null : cur1.next;
            cur2 = cur2 == null ? null : cur2.next;
        }
        return head.next;
    }
}
