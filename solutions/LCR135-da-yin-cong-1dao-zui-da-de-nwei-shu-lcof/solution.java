class Solution {
    public int[] printNumbers(int n) {
        int length=pow(n);
        int[] res=new int[length-1];
        for(int i=0;i<length-1;i++)
        res[i] = i+1;
        return res;
    }
    int pow(long n){
        int res=1,pow=10;
        for(;n>0;n>>=1){
            if((n&1)==1)
            res*=pow;
            pow*=pow;
        }
        return res;
    }
}
