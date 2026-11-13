class Solution {
    int len, k;
    char[] c;

    public String reverseStr(String s, int k) {
        len = s.length();
        this.k = k;
        c = s.toCharArray();
        return swap(0, len > k ? k - 1 : len - 1);
    }

    public String swap(int i, int j) {
        int temps = i;
        if (i >= len)
            return new String(c);
        else
            while (i < j) {
                char tmp = c[i];
                c[i] = c[j];
                c[j] = tmp;
                i++;
                j--;
            }
        return swap(temps + 2 * k, len - (temps + 2 * k) > k ? k + (temps + 2 * k) - 1 : len - 1);
    }
}
