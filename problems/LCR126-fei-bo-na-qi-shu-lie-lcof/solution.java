class Solution {
    public int fib(int n) {
        int a=0,b=1,sum=0;
        while(n--!=0){
            sum=(a+b)%1000000007;
            a=b;
            b=sum;
        }
        return a;
    }
}
