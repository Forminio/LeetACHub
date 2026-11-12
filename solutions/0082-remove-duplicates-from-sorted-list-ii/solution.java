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
    public ListNode deleteDuplicates(ListNode head) {
        if (head == null || head.next == null)
            return head;
        ListNode res = new ListNode(0, head),
                pre = res,
                left = res.next,
                right = res.next.next;
        while (right != null) {
            if (left.val != right.val) {
                left = right;
                pre = pre.next == left ? pre : pre.next;
            } else
                pre.next = right.next;
            right = right.next;
        }
        return res.next;
    }
}
