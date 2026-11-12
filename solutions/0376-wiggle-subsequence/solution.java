class Solution {
    public int wiggleMaxLength(int[] nums) {
        if(nums.length==1)
        return 1;
        int prior=nums[1]-nums[0];
        int res=prior!=0?2:1;
        for(int i=2;i<nums.length;i++){
            int current=nums[i]-nums[i-1];
            if((current<0&&prior>=0)||(current>0&&prior<=0)){
                res++;
                prior=current;
            }
        }
        return res;
    }
}
