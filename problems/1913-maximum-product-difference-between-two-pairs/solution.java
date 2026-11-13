class Solution {
    public int maxProductDifference(int[] nums) {
         int max1=Integer.MIN_VALUE,max2=Integer.MIN_VALUE;
            int min1=Integer.MAX_VALUE,min2=Integer.MAX_VALUE;
            for(int i=0;i<nums.length;i++){
                int tmp=nums[i];
                if(max2<=tmp){
                    if(tmp>max1) {
                        max2 = max1;
                        max1 = tmp;
                    }else {
                        max2 = tmp;
                    }
                }
                if(min2>=tmp){
                    if(tmp<min1) {
                        min2=min1;
                        min1=tmp;
                    }else {
                        min2 = tmp;
                    }
                }
            }
            return max1*max2-min1*min2;
        }
}
