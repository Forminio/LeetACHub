class Solution {
    public boolean isMatch(String s, String p) {
        int m=s.length()+1,n=p.length()+1;
        boolean[][] flag=new boolean[m][n];
        flag[0][0]=true;
        for(int i=2;i<n;i+=2){
            flag[0][i]=flag[0][i-2]&&p.charAt(i-1)=='*';
        }
        for(int i=1;i<m;i++)
        for(int j=1;j<n;j++){
            if(p.charAt(j-1)=='*'){
                if(flag[i][j-2])flag[i][j]=true;
                else if(flag[i-1][j]&&s.charAt(i-1)==p.charAt(j-2))flag[i][j]=true;
                else if(flag[i-1][j]&&p.charAt(j-2)=='.')flag[i][j]=true;
            }else{
                if(flag[i-1][j-1]&&s.charAt(i-1)==p.charAt(j-1))flag[i][j]=true;
                else if(flag[i-1][j-1]&&p.charAt(j-1)=='.')flag[i][j]=true;
            }
        }
        return flag[m-1][n-1];
    }
}
