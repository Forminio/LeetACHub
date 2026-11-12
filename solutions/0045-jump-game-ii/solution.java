class Solution {
    public int jump(int[] nums) {
        if (nums.length == 1)
            return 0;
        int res = 0;
        for (int i = 0; i < nums.length; i++) {
            int tmp = nums[i], j = i, max = 0;
            if (nums[i] + 1 >= nums.length - i)
                return res + 1;
            while (tmp != 0 && j++ < nums.length) {
                if (max <= nums[j] + j) {
                    max = nums[j] + j;
                    i = j - 1;
                }
                tmp--;
            }
            res++;
        }
        return 0;
    }
}
