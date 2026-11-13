class Solution {
    public int mySqrt(int x) {
        int left=1,right=x,res=0;
        while(left<=right){
            int mid=left + right >>> 1;;
            if(mid <= x/mid){
                left=mid+1;
                res=mid;
            }else{
                right=mid-1;
            }
        }
        return res;
    }
}
