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
    public ListNode insertionSortList(ListNode head) {
        if (head == null) {
            return head;
        }
        ListNode res = new ListNode(0, head), lastNode = res.next;
        head=head.next;
        while (head!= null) {
            if (lastNode.val <= head.val) {
                lastNode = lastNode.next;
            } else {
                ListNode pos = res;
                while (pos.next.val < head.val) {
                    pos = pos.next;
                }
                lastNode.next = head.next;
                head.next = pos.next;
                pos.next = head;
            }
            head = lastNode.next;
        }
        return res.next;
    }
}
