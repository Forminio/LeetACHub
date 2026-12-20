class Solution {
    public int lengthOfLongestSubstring(String s) {
        int[] hash = new int[128];
        char[] chs = s.toCharArray();
        int res = 0, left = 0, right = 0;
        while (right < chs.length) {
            hash[chs[right]]++;
            while(hash[chs[right]] > 1) {
                hash[chs[left++]]--;
            }
            res = Math.max(res, ++right - left);
        }
        return res;
    }
}
