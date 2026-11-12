class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        int max = 0;
        for (int i : nums2)
            max = Math.max(max, i);
        int[] index = new int[max + 1];
        for (int i = 0; i < nums2.length; i++) {
            index[nums2[i]] = i + 1;
        }
        int[] res = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            if (index[nums1[i]] == nums2.length || nums1[i] == max)
                res[i] = -1;
            else {
                int tmp = index[nums1[i]] ;
                while (tmp<nums2.length) {
                    if (nums2[tmp] > nums1[i])
                        break;
                    tmp++;
                }
                res[i] = tmp==nums2.length?-1:nums2[tmp];
            }
        }
        return res;
    }
}
