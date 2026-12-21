class Solution {
    public int longestSubarray(int[] nums) {
        int res = 0, left = 0, right = 0, hash = 0;
        while (right < nums.length) {
            if (nums[right] == 0)
                hash++;
            while (hash > 1) {
                if (nums[left++] == 0)
                    hash--;
            }
            res = Math.max(res, ++right - left);
        }
        return res - 1;
    }
}
