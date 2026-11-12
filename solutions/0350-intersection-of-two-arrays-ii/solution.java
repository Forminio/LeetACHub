class Solution {
    public int[] intersect(int[] nums1, int[] nums2) {
        int mask1[]=new int[1001];
        for(int i=0;i<nums1.length;i++)
        mask1[nums1[i]]++;
        int res1[]=new int[nums2.length];
        int idx=0;
        for(int i:nums2){
            if(mask1[i]!=0){
                res1[idx++]=i;
                mask1[i]--;
            }
        }
        int res2[]=new int[idx];
        for(int i=0;i<idx;i++){
            res2[i]=res1[i];
        }
        return res2;
    }
}
