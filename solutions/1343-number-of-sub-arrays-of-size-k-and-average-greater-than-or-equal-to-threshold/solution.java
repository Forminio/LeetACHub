class Solution {
    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int res = 0, sum = 0;
        for (int i = 0; i < k; i++) {
            sum += arr[i] - threshold;
        }
        res = sum >= 0 ? res + 1 : res;
        for (int i = k; i < arr.length; i++) {
            sum += arr[i] - arr[i - k];
            res = sum >= 0 ? res + 1 : res;
        }
        return res;
    }
}
