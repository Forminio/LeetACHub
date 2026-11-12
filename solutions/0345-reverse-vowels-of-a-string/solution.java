class Solution {
    public String reverseVowels(String s) {
        int[] hash=new int[127];
        char[] c={'a','e','i','o','u'};
        for(int i=0;i<c.length;i++){
            hash[(int)c[i]]++;
            hash[(int)(c[i]+'A'-'a')]++;
        }
        int i=0,j=s.length()-1;
        c=s.toCharArray();
        while(i<j){
            while(i<j&&(hash[c[i]]==0))i++;
            while(i<j&&(hash[c[j]]==0))j--;
            char tmp=c[i];
            c[i]=c[j];
            c[j]=tmp;
            i++;
            j--;
        }
        return  String.valueOf(c);
    }
}
