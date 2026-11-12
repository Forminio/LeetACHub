class Solution {
    public int minFlips(int[][] grid) {
        int res1=0;
        for(int i=0;i<grid.length;i++){
            int left=0,right=grid[0].length-1;
            while(left<right){
            if(grid[i][left++]!=grid[i][right--])
            res1++;
            }
        }
        int res2=0;
        for(int i=0;i<grid[0].length;i++){
            int up=0,down=grid.length-1;
            while(up<down){
            if(grid[up++][i]!=grid[down--][i])
            res2++;
            }
        }
        return Math.min(res1,res2);
    }
}
