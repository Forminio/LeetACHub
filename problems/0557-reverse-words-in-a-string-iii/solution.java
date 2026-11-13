class Solution {
    public String reverseWords(String s) {
        char[] c = s.toCharArray();
        int right = 0, left = right;
        while (right < s.length()) {
            while (right < s.length() && c[right] != ' ')
                right++;
            int i = left, j = right - 1;
            while (i < j) {
                char tmp = c[i];
                c[i] = c[j];
                c[j] = tmp;
                i++;
                j--;
            }
            left = ++right;
            right++;
        }
        return new String(c);
    }
}
