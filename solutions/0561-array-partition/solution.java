class Solution {
    public int arrayPairSum(int[] nums) {
        int res=0;
        if(nums.length<=9999){
            Arrays.sort(nums);
            for(int i=0;i<nums.length;i+=2){
                res+=nums[i];
            }
        }else{
        int[] count=new int[20001];
        for(int i:nums)
        count[i+10000]++;
        boolean f=true;
        for(int i=0;i<count.length;i++){
            if(count[i]>0){
                while(count[i]!=0){
                    if(f){
                        res+=i-10000;
                        f=false;
                    }else{
                        f=true;
                    }
                    count[i]--;
                }
            }
        }

        }
         return res;
    }
}
