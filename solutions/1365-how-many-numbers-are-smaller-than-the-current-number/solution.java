class Solution {
    public int[] smallerNumbersThanCurrent(int[] nums) {
         int arr[]=new int[101];
        for(int i=0;i<nums.length;i++){
            arr[nums[i]]++;
        }
        for(int i=1;i<101;i++){
            arr[i]+=arr[i-1];
        }
        int[] res=new int[nums.length];
        for(int i=0;i<nums.length;i++){
            res[i]=nums[i]==0?0:arr[nums[i]-1];
        }
        return res;
    }
}
