class Solution {
    public int minimumLevels(int[] possible) {
        int sum=0;
        for(int i:possible)
        sum+=i;
        sum=sum*2-possible.length;
        int pre=0;
        for(int i=0;i<possible.length;i++){
            pre+=possible[i]*2-1;
            if(pre*2>sum&&i+1!=possible.length)
            return i+1;
        }
        return -1;
    }
}
