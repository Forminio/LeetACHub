class Solution {
    public int minMovesToSeat(int[] seats, int[] students) {
        int[] seacount = new int[101];
        int[] stucount = new int[101];
        for (int i : seats)
            seacount[i]++;
        for (int i : students)
            stucount[i]++;
        int len = seats.length, i = 0, j = 0, res = 0;
        while (len > 0 && i < 101) {
            if (seacount[i] > 0) {
                while (seacount[i] > 0) {
                    while (stucount[j] == 0) {
                        j++;
                    }
                    res += i - j > 0 ? i - j : j - i;
                    len--;
                    stucount[j]--;
                    if (stucount[j] == 0)
                        j++;
                    seacount[i]--;
                }
            }
            i++;
        }
        return res;
    }
}
