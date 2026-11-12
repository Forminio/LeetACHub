class Solution {
     public String customSortString(String order, String s) {
        int[] cnts=new int[26];
        for(char c:s.toCharArray()){
            cnts[c-'a']++;
        }
        StringBuilder res=new StringBuilder();
        for(int i=0;i<order.length();i++){
            while(cnts[order.charAt(i)-'a']>0){
                res.append(order.charAt(i));
                cnts[order.charAt(i)-'a']--;
            }
        }
        for(int i=0;i<26;i++){
            while(cnts[i]>0){
                res.append((char)(i+'a'));
                cnts[i]--;
            }
        }
        return res.toString();
    }
}
