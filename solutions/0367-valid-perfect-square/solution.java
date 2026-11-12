class Solution {
    public boolean isPerfectSquare(int num) {
        int l=1,r=num;
        while(l<=r){
            int mid=l+(r-l)/2;
            if(mid<(double)num/mid)
            l=mid+1;
            else if(mid>(double)num/mid)
            r=mid-1;
            else{
            return true;
            }
        }
        return false;
    }
}
