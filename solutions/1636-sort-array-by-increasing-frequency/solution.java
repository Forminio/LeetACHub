class Solution {
    public int[] frequencySort(int[] nums) {
        int n = nums.length;
            int[] freq = new int[201];
            for (int i = 0; i < n; i++)
            {
                freq[nums[i] + 100]++;
            }
            for (int i = 0; i < n; i++)
            {
                nums[i] = freq[nums[i] + 100] * 1000/*移位思想*/ + (100 - nums[i]);
                //频次放在高位，排序后高频次元素在后
                //原数据“取反”，使原本的大数据变小，排序后使其更靠前
            }
            Arrays.sort(nums);
            for (int i = 0; i < n; i++)
            {
                nums[i] = 100 - nums[i] % 1000/*取模使只有最低的三位有效，即去掉了放在高位的频次*/;
                //再次取反还原数据
            }
            return nums;

    }
}
