class Solution {
    public int maximumUnits(int[][] boxTypes, int truckSize) {
        int[] nums = new int[1001];
        int res = 0, count = 0, tmp = 0;
        for (int i = 0; i < boxTypes.length; i++) {
            nums[boxTypes[i][1]] = boxTypes[i][0]+nums[boxTypes[i][1]];
        }
        for (int i = nums.length - 1; i > 0; i--) {
            if (nums[i] != 0) {
                count += nums[i];
                if (count < truckSize)
                    res += nums[i] * i;
                else{
                    res += (truckSize - tmp) * i;
                    return res;
                }
                tmp = count;
            }
        }
        return res;
    }
}
