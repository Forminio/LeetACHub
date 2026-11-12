class Solution {
    public int[] decrypt(int[] code, int k) {
        int n=code.length,sum=0;
        int[] res=new int[n];
        int r=k>0?k+1:n;
        k=Math.abs(k);
        for(int i=r-k;i<r;i++){
            sum+=code[i];
        }
        for(int i=0;i<n;i++){
            res[i]=sum;
            sum+=code[r%n]-code[(r-k)%n];
            r++;
        }
        return res;
    }
}
