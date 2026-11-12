class Solution {
    public int translateNum(int num) {
        String str=String.valueOf(num);
        int a=1,b=1;
        for(int i=2;i<=str.length();i++){
            String tmp=str.substring(i-2,i);
            int c=tmp.compareTo("10")>=0&&tmp.compareTo("25")<=0?a+b:b;
            a=b;
            b=c;
        }     
        return b;
    }
}
