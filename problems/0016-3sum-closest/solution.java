class Solution {
    public int threeSumClosest(int[] nums, int target) {
        int res = nums[0] + nums[1] + nums[2], tmp = res>target?res-target:target-res;
        Arrays.sort(nums);
        for (int i = 0; i < nums.length; i++) {
            int left = i + 1, right = nums.length - 1;
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];
                if (sum > target) {
                    right--; 
                    if (tmp > sum - target) {
                        res = sum;
                        tmp = sum - target;
                    }
                } else if (sum < target) {
                    left++;
                    if (tmp > target - sum) {
                        res = sum;
                        tmp = target - sum;
                    }
                } else {
                    return sum;
                }
            }

        }
        return res;
    }
}
