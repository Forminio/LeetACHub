class Solution {
    public long countSubarrays(int[] nums, long k) {
        int left = 0, right = 0;
        long res = 0, counts = 0;
        while (right < nums.length) {
            counts += nums[right];
            while ((long)(counts*(right - left + 1)) >= k) {
                counts -= nums[left++];
            }
            res += right - left + 1;
            right++;
        }
        return res;
    }
}
