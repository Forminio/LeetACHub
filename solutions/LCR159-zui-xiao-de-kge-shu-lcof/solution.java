class Solution {
    public int[] getLeastNumbers(int[] arr, int k) {
        int[] res=new int[k];
        quickSort(arr,0,arr.length-1);
        return Arrays.copyOf(arr, k);
    }
    void quickSort(int[] nums,int l,int r){
        if(l>r)return;
        int i=l,j=r;
        while(i<j){
            while(i<j&&nums[j]>=nums[l])j--;
            while(i<j&&nums[i]<=nums[l])i++;
            swap(nums,i,j);
        }
        swap(nums,i,l);
        quickSort(nums,l,i-1);
        quickSort(nums,i+1,r);
    }
    void swap(int[] nums,int i,int j){
        int tmp=nums[i];
        nums[i]=nums[j];
        nums[j]=tmp;
    }
}
