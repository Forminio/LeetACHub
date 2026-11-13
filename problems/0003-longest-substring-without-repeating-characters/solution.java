class Solution {
    public int lengthOfLongestSubstring(String s) {
        Map<Character,Integer> map=new HashMap<>();
        int res=0,tmp=0;
        for(int i=0;i<s.length();i++){
            int j=map.getOrDefault(s.charAt(i),-1);
            map.put(s.charAt(i),i);
            tmp=tmp<i-j?tmp+1:i-j;
            res=Math.max(res,tmp);
        }
        return res;
    }
}
