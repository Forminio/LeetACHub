class Solution {
    public long maximumSubarraySum(int[] nums, int k) {
        int[] hash = new int[100001];
        long res = 0, counts = 0, hashlen = 0;
        for (int i = 0; i < k; i++) {
            hash[nums[i]]++;
            if (hash[nums[i]] == 1)
                hashlen++;
            counts += nums[i];
        }
        if (hashlen == k)
            res = counts;
        for (int i = k; i < nums.length; i++) {
            counts += nums[i] - nums[i - k];
            hash[nums[i - k]]--;
            if (hash[nums[i - k]] == 0)
                hashlen--;
            hash[nums[i]]++;
            if (hash[nums[i]] == 1)
                hashlen++;
            if (hashlen == k)
                res = Math.max(res, counts);
        }
        return res;
    }
}
