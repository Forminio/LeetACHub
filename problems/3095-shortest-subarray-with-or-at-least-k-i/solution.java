class Solution {
    public int minimumSubarrayLength(int[] nums, int k) {
        int max=0;
        for(int i: nums){
            max=Math.max(max,i);
            if(max>k)
            return 1;
        }
        int res=100;
        for(int i=0;i<nums.length;i++){
            int tmp=0,count=0;
            for(int j=i;j<nums.length;j++){
                tmp|=nums[j];
                count++;
                if(tmp>=k)
                res=Math.min(res,count);
            }
        }
        return res==100?-1:res;
    }
}
