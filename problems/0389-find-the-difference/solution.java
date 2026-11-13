class Solution {
   public char findTheDifference(String s, String t) {
    int len = s.length();
    char[] chs = s.toCharArray();
    char[] cht = t.toCharArray();
    int res = 0;
    for (int i = 0; i < len; i++) {
        res ^= chs[i] ^ cht[i];
    }
    res ^= cht[len];
    return (char) res;
   }
}
