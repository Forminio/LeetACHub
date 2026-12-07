class Solution {
    public int singleNumber(int[] nums) {
        int last=0;
        for(int n : nums){
            last^=n;
        }
        return last;
    }
}
