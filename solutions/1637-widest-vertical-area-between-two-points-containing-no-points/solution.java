class Solution {
    public int maxWidthOfVerticalArea(int[][] points) {
        int[] nums=new int[points.length];
        for(int i=0;i<points.length;i++){
            nums[i]=points[i][0];
        }
        Arrays.sort(nums);
        int max=nums[1]-nums[0],tmp=nums[0];
        for(int i=0;i<nums.length;i++){
            max=Math.max(max,nums[i]-tmp);
            tmp=nums[i];
        }
        return max;
    }
}
