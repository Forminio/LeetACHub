class Solution {
    public int beautifulBouquet(int[] flowers, int cnt) {
        int[] hash=new int[100001];
        int left=0,right=0,res=0;
        while(right<flowers.length){
            hash[flowers[right]]++;
            while(hash[flowers[right]]>cnt){
                hash[flowers[left++]]--;
            }
            res+=++right-left;
        }
        return res;
    }
}
