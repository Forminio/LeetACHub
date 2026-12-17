class Solution {
    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int res=0,count=0,target = k * threshold;
        for(int i=0;i<k;i++){
            count+=arr[i];
        }
        res+=(count>=target)?1:0;
        for(int i=k;i<arr.length;i++){
            count+=arr[i]-arr[i-k];
            res+=(count>=target)?1:0;
        }
        return res;
    }
}
