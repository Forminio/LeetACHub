class Solution {
    public static int minPairSum(int[] nums) {
        int max=0;
        for(int i:nums){
            max=Math.max(max,i);
        }
        int[] count=new int[max+1];
        for(int i:nums){
            count[i]++;
        }
        int res=0,i=0,j=count.length-1;
        while(i<j-1){
            while(i<j&&count[i]==0)i++;
            while(i<j&&count[j]==0)j--;
            res=Math.max(res,i+j);
            count[i]--;
            count[j]--;
        }
        return res;
    }
}
