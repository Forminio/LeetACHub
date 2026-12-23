class Solution {
    public int maximumUniqueSubarray(int[] nums) {
        int res=0,left=0,right=0,counts=0;
        int[] hash=new int[10001];
        while(right<nums.length){
            counts+=nums[right];
            hash[nums[right]]++;
            while(hash[nums[right]]>1){
                hash[nums[left]]--;
                counts-=nums[left++];
            }
            res=Math.max(counts,res);
            right++;
        }
        return res;
    }
}
