class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        int min = nums1.length < nums2.length ? nums1.length : nums2.length;
        int[] tmp = new int[min];
        boolean[] hash = new boolean[1001];
        for (int i : nums1) {
            hash[i] = true;
        }
        int count = 0;
        for (int i : nums2) {
            if (hash[i]) {
                tmp[count++]=i;
                hash[i] = false;
            }
        }
        int[] res=new int[count];
        for(int i=0;i<count;i++){
            res[i]=tmp[i];
        }
        return res;
    }
}
