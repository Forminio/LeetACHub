class Solution {
    public int numSubarrayProductLessThanK(int[] nums, int k) {
        if (k <= 1)
            return 0;
        int res = 0, left = 0, right = 0;
        long counts = 1;
        while (right < nums.length) {
            counts *= nums[right];
            while (counts >= k) {
                counts /= nums[left++];
            }
            res += ++right - left;

        }
        return res;
    }
}
