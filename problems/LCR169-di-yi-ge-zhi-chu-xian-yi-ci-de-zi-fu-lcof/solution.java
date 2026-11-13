class Solution {
    public char dismantlingAction(String arr) {
        if(arr.length()==0) return ' ';
        char res = ' ';
        int min = arr.length();
        for(char c = 'a'; c <= 'z'; c++){
            int index = arr.indexOf(c);
            if(index > -1){
                int last = arr.lastIndexOf(c);
                if(index == last && min > index){
                    min = index;
                    res = c;
                }
            }
        }
        return res;
    }
}
