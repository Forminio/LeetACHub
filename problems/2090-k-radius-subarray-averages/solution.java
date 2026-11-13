class Solution {
    public int[] getAverages(int[] nums, int k) {
        int[] avg = new int[nums.length];
        long sum = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            avg[i] = -1;
            if (i < k) {
                avg[i] = -1;
                continue;
            }
            if (i > 2 * k) {
                sum -= nums[i - 2 * k - 1];
                avg[i - k] = (int) (sum / (2 * k + 1));
            } else if (i == 2 * k)
                avg[i - k] = (int) (sum / (2 * k + 1));
        }
        return avg;
    }
}
