class Solution {
    public int numIdenticalPairs(int[] nums) {
        Map<Integer,Integer> map=new HashMap<>();
        for(int i:nums)
        map.put(i,map.getOrDefault(i,0)+1);
        int count=0;
        for(Map.Entry<Integer,Integer> entry: map.entrySet()){
            int v=entry.getValue();
            count+=v*(v-1)/2;
        }
        return count;
    }
}
