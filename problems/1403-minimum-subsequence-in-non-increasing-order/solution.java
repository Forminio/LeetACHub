class Solution {
    public List<Integer> minSubsequence(int[] nums) {
        int sum = 0;
        int[] cnts = new int[501];
        for (int i : nums) {
            cnts[i]++;
            sum += i;
        }
        int tmp = 0;
        List<Integer> list = new ArrayList<>();
        for (int i = cnts.length - 1; i >= 0; i--) {
            while (cnts[i] > 0) {
                tmp += i;
                list.add(i);
                if (tmp > sum - tmp) {
                    return list;
                }
                cnts[i]--;
            }
        }
        return list;
    }
}
