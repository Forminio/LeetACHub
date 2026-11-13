class Solution {
    public int minSetSize(int[] arr) {
        int max = 0;
        for (int i : arr)
            max = Math.max(max, i);
        int[] cnts = new int[max + 1];
        int len = 0;
        for (int i : arr) {
            cnts[i]++;
            len = cnts[i] == 1 ? len + 1 : len;
        }
        int[] nums = new int[len];
        int a = 0;
        len = 0;
        for (int i = 0; i < cnts.length; i++) {
            if (cnts[i] != 0) {
                nums[a++] = cnts[i];
                len += cnts[i];
            }
        }
        Arrays.sort(nums);
        int res = 0, tmp = 0, j = nums.length - 1;
        while (tmp < len / 2) {
            tmp += nums[j];
            res++;
            j--;
        }
        return res;
    }
}
