class Solution {
    public int majorityElement(int[] nums) {
        int x = nums[0], a = 1;
        for (int i = 1; i < nums.length; i++) {
            if (a == 0) {
                x = nums[i];
                a++;
            } else if (x == nums[i]) {
                a++;
            } else {
                a--;
            }
        }
        return x;
    }
}
