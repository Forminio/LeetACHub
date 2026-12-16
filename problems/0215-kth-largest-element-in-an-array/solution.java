class Solution {
    public int findKthLargest(int[] nums, int k) {
        int[] hash = new int[20001];
        for (int n : nums) {
            hash[n + 10000]++;
        }
        int i = hash.length - 1;
        while (i >= 0) {
            if (hash[i] != 0) {
                k--;
                hash[i]--;
            }
            if (k == 0)
                return i - 10000;
            if (hash[i] == 0)
                i--;
        }
        return -1;
    }
}
