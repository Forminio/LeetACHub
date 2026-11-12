class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        int[] count=new int[4400];
        int[] res=new int[k];
        for(int i:nums)
        count[i+1000]++;
        int i=0;
        while(i<res.length){
            int max=0;
            for(int j=0;j<count.length;j++){
                if(count[j]>0&&max<=count[j]){
                    max=count[j];
                    res[i]=j-1000;
                }
            }
            count[res[i]+1000]=0;
            i++;
        }
        return res;
    }
}
