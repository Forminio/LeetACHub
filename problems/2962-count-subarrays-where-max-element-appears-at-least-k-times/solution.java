class Solution {
    public long countSubarrays(int[] nums, int k) {
        int left = 0, right = 0;
        long res = 0;
        int max = 0, maxcount = 0;
        for (int n : nums) {
            max = (max < n) ? n : max;
        }
        while (right < nums.length) {
            if (nums[right] == max) {
                maxcount++;
            }
            while (maxcount >= k) {
                if (nums[left++] == max) {
                    maxcount--;
                }
            }
            res += (long) left;
            right++;
        }
        return res;
    }
}
