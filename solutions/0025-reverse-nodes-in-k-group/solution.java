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
    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode res = head, left = res, leftNode = head, rightNode = null, right = null;
        int count = k;
        boolean first = true;
        while (head != null) {
            ListNode temp = left;
            while (head != null && --count > 0)
                head = head.next;
            count = k;
            if (head != null) {
                rightNode = head;
                right = rightNode.next;
                rightNode.next = null;
                if (!first)
                    left.next = null;
                left = reserve(leftNode);
                left.next = right;
                leftNode = right;
                head = right;
                if (first) {
                    res = rightNode;
                    first = false;
                } else
                    temp.next = rightNode;
            }
        }
        return res;
    }

    public ListNode reserve(ListNode head) {
        ListNode prev = null, res = head;
        while (head != null) {
            ListNode temp = head.next;
            head.next = prev;
            prev = head;
            head = temp;
        }
        return res;
    }
}
