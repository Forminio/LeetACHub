class Solution {
    public int maxVowels(String s, int k) {
        int[] hash = new int[26];
        char[] vowels={'a','e','i','u','o'};
        char[] ch= s.toCharArray();
        for(int i=0;i<vowels.length;i++){
            hash[vowels[i]-'a']++;
        }
        int res=0,count=0;
        for(int i=0;i<k;i++){
            if(hash[ch[i]-'a']==1)
            count++;
        }
        res=count;
        for(int i=k;i<ch.length;i++){
            count+=hash[ch[i]-'a']-hash[ch[i-k]-'a'];
            res=Math.max(res,count);
        }
        return res;
    }
}
