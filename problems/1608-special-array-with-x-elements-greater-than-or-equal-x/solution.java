class Solution {
    public int specialArray(int[] nums) {
        int[] arr=new int[1001];
        for(int i:nums){
            arr[i]++;
        }
        int le=nums.length;
        int tmp=0;
        for(int i=0;i<arr.length;i++){
            if(arr[i]!=0){
                if(le<=i) {
                    if (tmp < le)
                        return le;
                    else
                        return -1;
                }
                le-=arr[i];
                tmp=i;
            }
        }
        return -1;
    }
}
