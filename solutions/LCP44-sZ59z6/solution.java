class Solution {
    boolean[] hash = new boolean[1001];
    int res = 0;

    public int numColor(TreeNode root) {
        dfs(root);
        return res;
    }

    void dfs(TreeNode root) {
        if (root == null)
            return;
        if (!hash[root.val]) {
            res++;
            hash[root.val] = true;
        }
        dfs(root.left);
        dfs(root.right);
    }
}
