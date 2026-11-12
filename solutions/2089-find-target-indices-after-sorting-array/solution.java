class Solution {
    public List<Integer> targetIndices(int[] nums, int target) {
        int p1=0,p2=0;
        for(int i:nums){
            if(i<target){
                p1++;
            }else if(i==target){
                p2++;
            }
        }
        List<Integer> list=new ArrayList<Integer>();
        for(int i=p1;i<p1+p2;i++){
            list.add(i);
        }
        return list;
    }
}
