class Solution {
    public int countKConstraintSubstrings(String s, int k) {
        int[] hash = new int[2];
        int res = 0, left = 0, right = 0;
        char[] chs = s.toCharArray();
        while (right < chs.length) {
            hash[chs[right] - '0']++;
            while (hash[0] > k && hash[1] > k) {
                hash[chs[left++] - '0']--;
            }
            res += ++right - left;
        }
        return res;
    }
}
