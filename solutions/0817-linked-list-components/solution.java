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
    public int numComponents(ListNode head, int[] nums) {
        Arrays.sort(nums);
        int length = nums[nums.length - 1] + 1;
        boolean[] hash = new boolean[length];
        for (int i : nums) {
            hash[i] = true;
        }
        int res = 0;
        while (head != null) {
            ListNode tmp = head;
            while (head != null && head.val < length && hash[head.val]) {
                tmp = head;
                head = head.next;
            }
            if (tmp.val < length && hash[tmp.val])
                res++;
            while (head != null && (head.val >= length || !hash[head.val]))
                head = head.next;
        }
        return res;
    }
}
