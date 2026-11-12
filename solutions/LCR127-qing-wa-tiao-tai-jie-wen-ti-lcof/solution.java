class Solution {
    public int numWays(int n) {
        int a=1,b=1,sum;
        while(n--!=0){
            sum=(a+b)%1000000007;
            a=b;
            b=sum;
        }
        return a;
    }
}
