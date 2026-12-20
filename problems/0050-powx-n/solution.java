class Solution {
    public double myPow(double x, int n) {
        long m=n;
        return m>0?pow(x,m):1.0/pow(x,-m);
    }
    public double pow(double x,long n){
        double r=1;
        for(;n>0;n>>>=1){
            if((n&1)==1)
            r*=x;
            x*=x;
        }
        return r;
    }
}
