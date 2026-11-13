class Solution {
    public boolean areOccurrencesEqual(String s) {
        int[] nums=new int[26];
        for(char c : s.toCharArray()){
            nums[c-'a']++;
        }
        int tmp=0;
        for(int i:nums){
            if(i!=0){
                if(tmp==0){
                    tmp=i;
                }else{
                if(i!=tmp)
                return false;
                }
            }
        }
        return true;
    }
}
