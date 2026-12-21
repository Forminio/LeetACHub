class Solution {
    public int maximumLengthSubstring(String s) {
        int res=0,left=0,right=0;
        int[] hash=new int[26];
        char[] chs=s.toCharArray();
        while(right<chs.length){
            hash[chs[right]-'a']++;
            while(hash[chs[right]-'a']>2){
                hash[chs[left++]-'a']--;
            }
            res=Math.max(res,++right-left);
        }
        return res;
    }
}
