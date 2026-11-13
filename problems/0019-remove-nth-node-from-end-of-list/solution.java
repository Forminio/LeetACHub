/**
 * Definition for singly-linked list.
 * public class ListNode {
 * int val;
 * ListNode next;
 * ListNode() {}
 * ListNode(int val) { this.val = val; }
 * ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        int len = 0;
        ListNode cur = head;
        while (cur != null) {
            len++;
            cur = cur.next;
        }
        cur = head;
        int count = len - n;
        while (cur != null) {
            if (count == 1) {
                cur.next = n > 1 ? cur.next.next : null;
                return head;
            }
            if (count == 0) {
               return cur.next==null?null:cur.next;
            }
            count--;
            cur = cur.next;
        }
        return head;
    }
}
