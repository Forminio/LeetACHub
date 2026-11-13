class Solution {
    public int search(int[] nums, int target) {
       int i=0,j=nums.length;
       while(1<j-i){
           int m=(i+j)>>>1;
           if(target<nums[m]){
               j=m;
           }else{
               i=m;
           }
       }
       if(nums[i]==target)
       return i;
       return -1;
    }
}
