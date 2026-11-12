class Solution {
    public int maximumElementAfterDecrementingAndRearranging(int[] arr) {
        int[] cnts = new int[arr.length + 1];
        for (int i : arr) {
            if (i > arr.length) {
                i = arr.length;
            }
            cnts[i]++;
        }
        int tmp = 0;
        for (int i = 1; i < cnts.length; i++) {
            if (cnts[i] == 0)
                tmp++;
            else
                tmp -= Math.min(cnts[i] - 1, tmp);
        }
        return arr.length - tmp;
    }
}
