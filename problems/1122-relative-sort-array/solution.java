class Solution {
    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] nums=new int[1001];
        for(int i=0;i<arr1.length;i++){
            nums[arr1[i]]++;
        }
        int idx=0;
        int[] res=new int[arr1.length];
        for(int i=0;i<arr2.length;i++){
            if(nums[arr2[i]]!=0){
                while(nums[arr2[i]]!=0){
                    res[idx++]=arr2[i];
                    nums[arr2[i]]--;
                }
            }
        }
        for(int i=0;i<nums.length;i++){
            if(nums[i]!=0)
            while(nums[i]!=0){
                    res[idx++]=i;
                    nums[i]--;
            }
        }

        return res;
    }
}
