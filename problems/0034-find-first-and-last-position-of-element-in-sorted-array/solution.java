class Solution {
    public int[] searchRange(int[] nums, int target) {
        int[] res={-1,-1};
        if(nums.length==0)
        return res;
        int l=0,r=nums.length-1;
        while(l<=r){
            int mid=l+r>>1;
            if(nums[mid]>target)
            r=mid-1;
            else if(nums[mid]<target)
            l=mid+1;
            else{
                res[0]=mid;
                r=mid-1;
            }
        }
        l=0;
        r=nums.length-1;
        while(l<=r){
            int mid=l+r>>1;
            if(nums[mid]>target)
            r=mid-1;
            else if(nums[mid]<target)
            l=mid+1;
            else{
                res[1]=mid;
                l=mid+1;
            }
        }
        return res;
    }
}
