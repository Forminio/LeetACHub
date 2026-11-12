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
    public ListNode reverseEvenLengthGroups(ListNode head) {
        if (head == null || head.next == null || head.next.next == null)
            return head;
        int leftpos = 2, rightpos = 3, k = 2, count = 2, lastleft = 1, lastright = 0;
        ListNode res = head, left = head, leftNode = head.next, right = null, rightNode = null,
                lastNode = null;
        while (head != null) {
            while (head.next != null && --leftpos > 1) {
                head = head.next;
                lastleft++;
            }
            left = head;
            leftNode = left.next;
            ListNode temp = left;
            while (head != null && --rightpos > 0) {
                head = head.next;
                lastright++;
            }
            if (rightpos != 0) {
                lastright--;
            }
            if (head != null) {
                rightNode = head;
                right = rightNode.next;
                rightNode.next = null;
                left.next = null;
                left = reverse(leftNode);
                left.next = right;
                temp.next = rightNode;
                head = right;
                lastNode = leftNode;
            }
            if (rightpos != 0) {
                if (lastleft != 0 && lastleft % 2 == 0) {
                    lastNode.next = null;
                    leftNode = right;
                    rightNode = right;
                    while (rightNode.next != null)
                        rightNode = rightNode.next;
                    left = reverse(leftNode);
                    lastNode.next = rightNode;
                    return res;
                } else if (lastright != 0 && lastright % 2 == 0) {
                    left = right;
                    while (--lastleft > 0)
                        left = left.next;
                    lastNode = left;
                    leftNode = left.next;
                    rightNode = left.next;
                    while (--lastright > 0)
                        rightNode = rightNode.next;
                    left = reverse(leftNode);
                    lastNode.next = rightNode;
                    return res;
                }
            }
            lastleft = 1;
            lastright = 0;
            k = 2 * count;
            count++;
            leftpos = k;
            rightpos = k + 1;
        }
        return res;
    }

    public ListNode reverse(ListNode head) {
        ListNode res = head, prev = null;
        while (head != null) {
            ListNode temp = head.next;
            head.next = prev;
            prev = head;
            head = temp;
        }
        return res;
    }
}
