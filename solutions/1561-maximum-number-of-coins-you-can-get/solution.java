class Solution {
    public int maxCoins(int[] piles) {
        int max = 0;
        for (int i : piles)
            max = Math.max(max, i);
        int[] cnts = new int[max + 1];
        for (int i : piles)
            cnts[i]++;
        int count = piles.length / 3, res = 0;
        boolean flag = true;
        loop:for (int i = cnts.length - 1; i >= 0; i--) {
            if (cnts[i] != 0) {
                while (cnts[i] != 0) {
                    flag = !flag;
                    if (flag) {
                        res += i;
                        count--;
                    }
                    if (count == 0)
                        break loop;
                    cnts[i]--;
                }
            }
        }
        return res;
    }
}
