class Solution {
    public int maxSubarrayLength(int[] nums, int k) {
        int res = 0, left = 0, right = 0;
        Map<Integer, Integer> hash = new HashMap<Integer, Integer>();
        while (right < nums.length) {
            int count = hash.getOrDefault(nums[right], 0) + 1;
            hash.put(nums[right], count);
            while (hash.get(nums[right]) > k) {
                count = hash.get(nums[left]) - 1;
                hash.put(nums[left++], count);
            }
            res = Math.max(++right - left, res);
        }
        return res;
    }
}
