class Solution {
    public int[] fairCandySwap(int[] aliceSizes, int[] bobSizes) {
        int a=0,b=0;
        int[] count=new int[100001];
        for(int k:aliceSizes){
            a+=k;
            count[k]++;
        }
        for(int k:bobSizes)
        b+=k;
        int average=(a-b)/2;
        int[] res=new int[2];
        for(int y:bobSizes){
            int x=y+average;
            if((x>=1&&x<count.length)&&count[x]!=0){
                res[0]=x;
                res[1]=y;
            }
        }
        return res;
    }
}
