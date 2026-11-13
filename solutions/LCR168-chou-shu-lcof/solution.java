class Solution {
    public int nthUglyNumber(int n) {
        int a=0,b=0,c=0;
        int[] nums=new int[n];
        nums[0]=1;
        for(int i=1;i<n;i++){
            int n1=nums[a]*2,n2=nums[b]*3,n3=nums[c]*5;
            nums[i]=Math.min(Math.min(n1,n2),n3);
            if(nums[i]==n1)a++;
            if(nums[i]==n2)b++;
            if(nums[i]==n3)c++;
        }
        return nums[n-1];
    }
}
