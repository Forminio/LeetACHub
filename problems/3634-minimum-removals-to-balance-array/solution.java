class Solution {
    public int minRemoval(int[] nums, int k) {
        Arrays.sort(nums);
        int res = nums.length,left = 0, right = 0;
        while (right < nums.length) {
            while (nums[right] > (long)nums[left] * k) {
                left++;
            }
            res=Math.min(res,(nums.length-(right++-left)));
        }
        return res-1;
    }
}
