class Solution {
    public int[] getAverages(int[] nums, int k) {
         int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);          // 默认全 -1，左右边界自动处理

        int window = 2 * k + 1;
        if (window > n) return res;    // 放不下任何完整窗口，直接返回全 -1

        long sum = 0;
        // 第一个完整窗口 [0, 2k]
        for (int i = 0; i < window; i++) sum += nums[i];
        res[k] = (int) (sum / window);

        // 中心从 k+1 滑到 n-k-1
        for (int i = k + 1; i + k < n; i++) {
            sum += nums[i + k] - nums[i - k - 1];
            res[i] = (int) (sum / window);
        }
        return res;
    }
}
