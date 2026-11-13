class Solution {
   public  int findKthLargest(int[] nums, int k) {
        int[] cnts=new int[20001];
        int res=0;
        for(int i: nums){
            cnts[i+10000]++;
        }
        for(int i=cnts.length-1;k>0;i--){
           if(cnts[i]!=0){
                k-=cnts[i];
                res=i-10000;
            }
        }
        return res;
    }
}
