class Solution {
    public double trimMean(int[] arr) {
        /*
        int[] nums=new int[100001];
        int le=arr.length;
        for(int i=0;i<le;i++){
            nums[arr[i]]++;
        }
        */
        Arrays.sort(arr);
        int average=0;
        double minCount=arr.length*0.05,maxCount=arr.length*0.05;
        for(double i=minCount;i<arr.length-maxCount;i++){
            average+=arr[(int)i];
        }
        return average*1.0/(arr.length-minCount-maxCount);
    }
}
