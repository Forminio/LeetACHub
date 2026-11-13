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
    public ListNode modifiedList(int[] nums, ListNode head) {
        Arrays.sort(nums);
        int length = nums[nums.length - 1] + 1;
        boolean[] hash = new boolean[length];
        for (int i : nums) {
            hash[i] = true;
        }
        ListNode tmp = new ListNode(0);
        tmp.next = head;
        ListNode res = tmp;
        while (tmp.next != null) {
            if (tmp.next.val < length && hash[tmp.next.val])
                tmp.next = tmp.next.next;
            else
                tmp = tmp.next;
        }
        return res.next;
    }
}
