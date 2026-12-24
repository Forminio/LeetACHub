class Solution {
    public int longestOnes(int[] nums, int k) {
        int res=0,left=0,right=0,count=0;
        while(right<nums.length){
           if(nums[right]==0)count++;
            while(count>k){
                if(nums[left++]==0)
                count--;
            }
            res=Math.max(res,++right-left);
        }
        return res;
    }
}
