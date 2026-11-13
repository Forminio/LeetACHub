class Solution {
    public boolean checkIfPangram(String sentence) {
        boolean [] flag = new boolean [26];
        int count = 0;
        for(char c:sentence.toCharArray()){
            if(!flag[c-'a']){
                count++;
                flag[c-'a'] = true;
            }
        } 
        return count == 26;
    }
}
