class Solution {
    public int missingNumber(int[] nums) {
        boolean[] flag=new boolean[nums.length+1];
        for(int i=0;i<nums.length;i++){
            flag[nums[i]]=!flag[nums[i]];
            flag[i]=!flag[i];
        }
        flag[nums.length]=!flag[nums.length];
        int res=0;
        for(boolean f:flag){
            if(f)
            return res;
            res++;
        }
        return 0;
    }
}
