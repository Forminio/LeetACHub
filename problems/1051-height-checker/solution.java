class Solution {
    public int heightChecker(int[] heights) {
       int[] nums=new int[101];
        for(int i=0;i<heights.length;i++){
            nums[heights[i]]++;
        }
        int idx=0,count=0;
        for(int i=1;i<101;i++){
            for(int j=1;j<=nums[i];j++){
                if(heights[idx]!=i)
                    count++;
                ++idx;
            }
        }
        return count;
    }
}
