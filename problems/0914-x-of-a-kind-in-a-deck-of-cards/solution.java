class Solution {
    private int gcd(int x,int y){
        return y>0?gcd(y,x%y):x;
    }
    public boolean hasGroupsSizeX(int[] deck) {
        int[] nums=new int[10004];
        for(int i:deck){
            nums[i]++;
        }
        int g=0;
        for(int i:nums){
            if(i!=0)
            g=gcd(g,i);
            if(g==1)
            return false;
        }
        return true;
    }
}
