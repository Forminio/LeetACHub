class Solution {
    public int maxValue(int[][] grid) {
        for(int j=0;j<grid[0].length-1;j++){
            grid[0][j+1]+=grid[0][j];
        }
        for(int i=0;i<grid.length-1;i++){
            grid[i+1][0]+=grid[i][0];
        }
        for(int i=1;i<grid.length;i++){
            for(int j=1;j<grid[0].length;j++){
                grid[i][j]+=grid[i-1][j]<grid[i][j-1]?grid[i][j-1]:grid[i-1][j];
            }
        }
        return grid[grid.length-1][grid[0].length-1];
    }
}
