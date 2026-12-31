class Solution {
    public long countGood(int[] nums, int k) {
        int left = 0, right = 0, tmp = 0;
        long res = 0;
        Map<Integer, Integer> hash = new HashMap<Integer, Integer>();
        while (right < nums.length) {
            int count = hash.getOrDefault(nums[right], 0);
            tmp += count;
            hash.put(nums[right], count + 1);
            while (tmp >= k) {
                count = hash.getOrDefault(nums[left], 0) - 1;
                tmp -= count;
                hash.put(nums[left], count);
                if (count == 0) {
                    hash.remove(nums[left]);
                }
                left++;
            }
            res += left;
            right++;
        }
        return res;
    }
}
