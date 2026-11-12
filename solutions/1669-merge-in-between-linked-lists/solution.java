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
    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        ListNode res = list1,
                temp = list1;
        while (b != -1) {
            temp = temp.next;
            b--;
        }
        while (a != 1) {
            a--;
            list1 = list1.next;
        }
        list1.next = list2;
        while (list2.next != null)
            list2 = list2.next;
        list2.next = temp;
        return res;
    }
}
