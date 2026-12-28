class Solution {
    public int numberOfSubstrings(String s) {
        int[] hash = new int[3];
        char[] chs = s.toCharArray();
        int left = 0, right = 0, res = 0;
        for (char c : chs) {
            hash[c - 'a']++;
            while(hash[0]>0&&hash[1]>0&&hash[2]>0){
                hash[chs[left++]-'a']--;
            }
            res+=left;
        }
        return res;
    }
}
