class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int l=0,r=matrix[0].length-1,num=matrix.length-1;
        for(int i=0;i<matrix.length;i++){
            if(matrix[i][0]>target){
                num=i-1;
                break;
            }else if(matrix[i][0]==target)
            return true;
        }
        if(num<0)
        return false;
        while(l<=r){
            int mid=l+r>>>1;
            if(matrix[num][mid]>target){
                r=mid-1;
            }else if(matrix[num][mid]<target){
                l=mid+1;
            }else
            return true;
        }
        return false;
    }
}
