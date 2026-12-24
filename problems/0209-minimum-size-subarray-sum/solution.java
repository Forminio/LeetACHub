class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int res=Integer.MAX_VALUE,left=0,right=0;
        long count=0;
        while(right<nums.length){
            count+=(long)nums[right];
            while(count>=target){
                res=Math.min(res,right-left+1);
                count-=(long)nums[left++];
            }
            right++;
        }
        return (res==Integer.MAX_VALUE)?0:res;
    }
}
