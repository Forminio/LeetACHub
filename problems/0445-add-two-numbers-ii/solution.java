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
        ListNode res = new ListNode(0), next = res, temp = null;
        l1 = reserve(l1);
        l2 = reserve(l2);
        int pos = 0;
        boolean flag = true;
        while (l1 != null || l2 != null || pos != 0) {
            int sum = 0;
            if (l1 != null && l2 != null)
                sum = l1.val + l2.val + pos;
            else if (l2!=null)
                sum = l2.val + pos;
            else if (l1 != null)
                sum = l1.val + pos;
            else
                sum = pos;
            pos = sum / 10;
            next.next = new ListNode(sum % 10);
            if (flag) {
                temp = next.next;
                flag = false;
            } else {
                ListNode mark = next.next;
                temp.next = null;
                mark.next = res.next;
                res.next = mark;
            }
            next = temp;
            if (l1 != null)
                l1 = l1.next;
            if (l2 != null)
                l2 = l2.next;
        }
        return res.next;
    }

    public ListNode reserve(ListNode head) {
        ListNode pre = null;
        while (head != null) {
            ListNode temp = head.next;
            head.next = pre;
            pre = head;
            head = temp;
        }
        return pre;
    }
}
