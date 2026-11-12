class Solution {
    public void wiggleSort(int[] nums) {
        int max = 0;
        for (int i : nums) {
            max = Math.max(i, max);
        }
        int[] cnts = new int[max + 1];
        for (int i : nums) {
            cnts[i]++;
        }
        int j = 0;
        for (int i = cnts.length - 1; i >= 0; i--) {

            while (cnts[i] != 0) {
                nums[j++] = i;
                cnts[i]--;
            }

        }
        int[] tmp = new int[nums.length];
        int i = 0, k = 0;
        j = nums.length / 2;
        while (i < nums.length) {
            if (i % 2 == 0)
                tmp[i] = nums[j++];
            else
                tmp[i] = nums[k++];
            i++;
        }
        for (int m = 0; m < nums.length; m++) {
            nums[m] = tmp[m];
        }
    }
}
