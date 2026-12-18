class Solution {
    public long maxSum(List<Integer> nums, int m, int k) {
        long res = 0, counts = 0;
        Map<Integer, Integer> hash = new HashMap<Integer, Integer>();
        for (int i = 0; i < k; i++) {
            counts += nums.get(i);
            hash.put(nums.get(i), hash.getOrDefault(nums.get(i), 0) + 1);
        }
        if (hash.size() >= m)
            res = counts;
        for (int i = k; i < nums.size(); i++) {
            counts += nums.get(i) - nums.get(i - k);
            hash.put(nums.get(i), hash.getOrDefault(nums.get(i), 0) + 1);
            hash.put(nums.get(i - k), hash.getOrDefault(nums.get(i - k), 0) - 1);
            if (hash.get(nums.get(i - k)) == 0)
                hash.remove(nums.get(i - k));
            if (hash.size() >= m)
                res = Math.max(res, counts);
        }
        return res;
    }
}
