class Solution {
    public boolean isHappy(int n) {
        int[] count = new int[10];
        while (n != 1) {
            int tmp = 0;
            if (n < count.length) {
                if (count[n] != 0)
                    break;
                count[n]++;
            }
            while (n > 0) {
                tmp += Math.pow((n % 10), 2);
                n /= 10;
            }
            n = tmp;
        }
        return n == 1;
    }
}
