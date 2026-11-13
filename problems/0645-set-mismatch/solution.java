class Solution {
    public int[] findErrorNums(int[] nums) {
        int[] res=new int[2];
        int[] count=new int[nums.length+1];
        int x=0,sum=0,set=0;
        for(int i=0;i<nums.length;i++){
            sum += nums[i];
            if (count[nums[i]] == 0) set += nums[i];
            count[nums[i]]++;
            x^=nums[i]^(i+1);
        }
    
        res[0]=sum-set;
        res[1]=x^res[0];
        return res;
    }
}
