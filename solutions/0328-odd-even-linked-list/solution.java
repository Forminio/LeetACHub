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
    public ListNode oddEvenList(ListNode head) {
        if (head == null)
            return null;
        ListNode res = new ListNode(0, head),
                first = head, last = head.next, next = first.next;
        int count = 2;
        while (last != null) {
            if (count % 2 != 0) {
                next.next = last.next;
                last.next = first.next;
                first.next = last;
                first = first.next;
                next = next.next;
                last = next;
            } else
                last = last.next;

            count++;
        }
        return res.next;
    }
}
