class Solution {
    public int maxVowels(String s, int k) {
        int res = 0, count = 0;
        int[] hash = new int[26];
        char[] tmp = { 'a', 'e', 'i', 'o', 'u' };
        char[] ch = s.toCharArray();
        for (int i = 0; i < tmp.length; i++) {
            hash[tmp[i] - 'a']++;
        }
        for (int i = 0; i < k; i++) {
            if (hash[ch[i] - 'a']==1)
                count++;
        }
        res = Math.max(res, count);
        for (int i = k; i < ch.length; i++) {
            count += hash[ch[i] - 'a'] - hash[ch[i - k] - 'a'];
            res = Math.max(res, count);
        }
        return res;
    }
}
