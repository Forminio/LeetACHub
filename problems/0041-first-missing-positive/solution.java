class Solution {
    public int firstMissingPositive(int[] nums) {
        Arrays.sort(nums);
        int x = 1;
        if (nums[0] > 1)
            return 1;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] <= 0)
                continue;
            if (x != nums[i]) {
                if (nums[i] == nums[i - 1])
                    x--;
                else
                    return x;
            }
            x++;
        }
        if (--x < 0)
            return 1;
        return x + 1;
    }
}
