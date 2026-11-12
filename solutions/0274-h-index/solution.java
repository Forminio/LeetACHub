class Solution {
    public int hIndex(int[] citations) {
        int[] count=new int[1001];
        for(int i : citations){
            count[i]++;
        }
        int n=citations.length;
        for(int i=0;i<count.length;i++){
            if(count[i]>0){
                while(count[i]!=0){
                    if(n<=i)
                    return n;
                    n--;
                    count[i]--;
                }
            }
        }
        return 0;
    }
}
