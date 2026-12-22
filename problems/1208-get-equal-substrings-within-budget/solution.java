class Solution {
    public int equalSubstring(String s, String t, int maxCost) {
        int res=0,Cost=0,left=0,right=0;
        char[] schs=s.toCharArray();
        char[] tchs=t.toCharArray();
        while(right<schs.length){
            Cost+=Math.abs(schs[right]-tchs[right]);
            while(maxCost<Cost){
                Cost-=Math.abs(schs[left]-tchs[left++]);
            }
            res=Math.max(res,++right-left);
        }
        return res;
    }
}
