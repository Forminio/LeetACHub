class Solution {
    public int numberOfSubstrings(String s, int k) {
        int left = 0, right = 0, res = 0;
        char[] chs = s.toCharArray();
        int[] hash = new int[128];
        while (right < chs.length) {
            hash[chs[right]]++;
            while (hash[chs[right]] > k - 1) {
                hash[chs[left++]]--;
            }
            res += left;
            right++;
        }
        return res;
    }
}
