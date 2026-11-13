class Solution {
    public int myAtoi(String str) {
        int res=0,i=0,sign=1,max=Integer.MAX_VALUE/10;
        if(str.length()==0)return 0;
        while(str.charAt(i)==' ')
        if(++i==str.length())return 0;
        if(str.charAt(i)=='-')sign=-1;
        if(str.charAt(i)=='-'||str.charAt(i)=='+')++i;
        for(;i<str.length();i++){
            if(str.charAt(i)<'0'||str.charAt(i)>'9')break;
            if(res>max||res==max&&str.charAt(i)>'7')return sign==1?Integer.MAX_VALUE:Integer.MIN_VALUE;
            res=res*10+str.charAt(i)-'0';
        }
        return sign*res;
    }
}
