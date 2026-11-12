class Solution {
    public int largestPerimeter(int[] nums) {
       Arrays.sort(nums);
        int res=0;
        int a=nums.length-1,b=nums.length-2;
        for(int i=nums.length-3;i>=0;i--){
            if(nums[b]+nums[i]>nums[a]||nums[a]-nums[b]<nums[i]){
                return nums[a]+nums[b]+nums[i];
            }
            a--;
            b--;
        }
        return res;
    }
}
