class Solution {
    int res=-1,min=0;
    public int findSecondMinimumValue(TreeNode root) {
        min=root.val;
        dfs(root);
        return res;
    }
    void dfs(TreeNode root){
        if(root==null)return;
        if(root.val!=min){
            if(res==-1)
            res=root.val;
            else
            res=Math.min(root.val,res);
        }
        dfs(root.left);
        dfs(root.right);
    }
}
