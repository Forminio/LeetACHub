class Solution {
    public void nextPermutation(int[] nums) {
        int i=nums.length-1,j=nums.length,tmp;
        while(i>=1&&nums[i]<=nums[--i]);
        while(j>=1&&nums[--j]<=nums[i]);
        if(i!=j){
        tmp=nums[i];
        nums[i++]=nums[j];
        nums[j]=tmp;
        }
        int right=nums.length-1;
        while(i<right){
            tmp=nums[right];
            nums[right--]=nums[i];
            nums[i++]=tmp;
        }
    }
}
