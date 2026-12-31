class Solution {
    public int countCompleteSubarrays(int[] nums) {
        int left = 0, right = 0, res = 0, count1 = 0, count2 = 0;
        int[] hash1 = new int[2001];
        int[] hash2 = new int[2001];
        for (int n : nums) {
            count1 += (hash1[n]++ == 0) ? 1 : 0;
        }
        while (right < nums.length) {
            count2 += (hash2[nums[right]]++ == 0) ? 1 : 0;
            while (count1 <= count2) {
                
                count2 -= (--hash2[nums[left++]] == 0) ? 1 : 0;
            }
            res += left;
            right++;
        }
        return res;
    }
}
