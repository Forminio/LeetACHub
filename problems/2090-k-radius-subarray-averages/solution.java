class Solution {
    public int[] getAverages(int[] nums, int k) {
        int n = nums.length;
        int[] res = new int[n];
        for (int i = 0; i < nums.length; i++)
            res[i] = -1;
        int window = 2 * k + 1;
        if (window > n)
            return res;
        long sum = 0;
        for (int i = 0; i < window; i++)
            sum += nums[i];
        res[k] = (int) (sum / window);

        for (int i = k + 1; i + k < n; i++) {
            sum += nums[i + k] - nums[i - k - 1];
            res[i] = (int) (sum / window);
        }
        return res;
    }
}
