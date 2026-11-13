class Solution {
    private boolean visited[][];
    public boolean exist(char[][] board, String word) {
        char[] words=word.toCharArray();
        for(int i=0;i<board.length;i++){
            for(int j=0;j<board[i].length;j++){
                visited=new boolean[board.length][board[0].length];
                if(dfs(board,words,i,j,0))
                return true;
            }
        }
        return false;
    }
    boolean dfs(char[][] board,char[] words,int i,int j,int k){
        if(i<0||i>=board.length||j<0||j>=board[i].length||board[i][j]!=words[k])return false;
        if(k==words.length-1)return true;
        board[i][j]='0';
        boolean res=dfs(board,words,i+1,j,k+1)||dfs(board,words,i,j+1,k+1)||dfs(board,words,i-1,j,k+1)||dfs(board,words,i,j-1,k+1);
        board[i][j]=words[k];
        return res;
    }
}
