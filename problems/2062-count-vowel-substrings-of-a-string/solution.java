class Solution {
    public int countVowelSubstrings(String word) {
        int left = 0, right = 0, res = 0, start = 0;
        int[] hash = new int[128];
        char[] chs = word.toCharArray();

        while (right < chs.length) {
            if (chs[right] != 'a' && chs[right] != 'e'
                    && chs[right] != 'i' && chs[right] != 'o'
                    && chs[right] != 'u') {

                hash = new int[128];
                left = right + 1;
                start = left;
                right++;
            } else {
                hash[chs[right]]++;

                while (hash['a'] > 0 && hash['e'] > 0
                        && hash['i'] > 0 && hash['o'] > 0
                        && hash['u'] > 0) {
                    hash[chs[left++]]--;
                }

                res += left - start;
                right++;
            }
        }
        return res;
    }
}
