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
    public int pairSum(ListNode head) {
        int i = 0, res = 0;
        ListNode fast = head, slow = head, pre = null;
        while (fast != null && fast.next != null) {
            fast = fast.next.next;
            slow = slow.next;
            ListNode temp = head.next;
            head.next = pre;
            pre = head;
            head = temp;
        }
        while (slow != null) {
            res = Math.max(slow.val + pre.val, res);
            pre = pre.next;
            slow = slow.next;
        }
        return res;
    }
}
