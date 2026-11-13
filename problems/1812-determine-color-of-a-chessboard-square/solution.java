class Solution {
    public boolean squareIsWhite(String coordinates) {
        char[] c=coordinates.toCharArray();
        if((c[0]-'a')%2==0){
            if(c[1]%2==1)
            return false;
            else
            return true;
        }else{
            if(c[1]%2==0)
            return false;
            else
            return true;
        }
    }
}
