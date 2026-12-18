class Solution {
    public int minimumRecolors(String blocks, int k) {
        int res = 0, counts = 0;
        char[] ch = blocks.toCharArray();
        for (int i = 0; i < k; i++) {
            if (ch[i] == 'W')
                counts++;
        }
        res = counts;
        for (int i = k; i < ch.length; i++) {
            counts += (ch[i] == 'W' ? 1 : 0) - (ch[i - k] == 'W' ? 1 : 0);
            res = Math.min(res, counts);
        }
        return res;
    }
}
