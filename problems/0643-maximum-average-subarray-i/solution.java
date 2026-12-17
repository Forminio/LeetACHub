class Solution {
    public double findMaxAverage(int[] nums, int k) {
        double res=0;
        int counts=0;
        for(int i=0;i<k;i++){
            counts+=nums[i];
        }
        res=counts;
        for(int i=k;i<nums.length;i++){
            counts+=nums[i]-nums[i-k];
            res=(res>counts)?res:counts;
        }
        return res*1.0/k;
    }
}
