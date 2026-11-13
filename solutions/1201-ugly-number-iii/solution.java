class Solution {
    private long gcd(long x,long y){
        return y>0?gcd(y,x%y):x;
    }
    private long lcm(long x,long y){
        return x/gcd(x,y)*y;
    }
    private boolean check(int mid,int n,int a,int b,int c){
        long ab=lcm(a,b),ac=lcm(a,c),bc=lcm(b,c),abc=lcm(lcm(a,b),c);
        long cnt=(long)mid/a+mid/b+mid/c-mid/ab-mid/ac-mid/bc+mid/abc;
        return cnt>=n;
    }
    public int nthUglyNumber(int n, int a, int b, int c) {
        int lef=1,rig=Integer.MAX_VALUE;
        while(lef<rig){
            int mid=lef+(rig-lef)/2;
            if(check(mid,n,a,b,c))rig=mid;
            else lef=mid+1;
        }
        return rig;
    }
}
