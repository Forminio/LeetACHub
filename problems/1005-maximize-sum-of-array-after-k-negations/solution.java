class Solution {
    public int largestSumAfterKNegations(int[] nums, int k) {
        int[] cnts = new int[201];
        int[] cnts1 = new int[201];
        for (int i : nums) {
            cnts[i + 100]++;
        }
        int res = 0;
        for (int i = 0; i < cnts.length; i++) {
            while (cnts[i] != 0) {
                if (i - 100 < 0 && k > 0) {
                    res += (i - 100) * -1;
                    cnts1[(i - 100) * -1 + 100]++;
                    k--;
                } else {
                    res += i - 100;
                    cnts1[i]++;
                }
                cnts[i]--;
            }
        }
        int min = 0;
        for(int i=0;i<cnts1.length;i++){
            if(cnts1[i]>0){
                min=i-100;
                break;
            }
        }
        return res - (k % 2 == 0 ? 0 : 2 * min);
    }
}
