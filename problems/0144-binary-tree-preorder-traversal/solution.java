/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public List<Integer> preorderTraversal(TreeNode root) {
        TreeNode cur = root;
        List<Integer> list = new ArrayList<>();
        getCur(cur,list);

        return list;
    }

    public void getCur(TreeNode cur, List<Integer> list) {
        if(cur==null)
            return;
        list.add(cur.val);
        getCur(cur.left, list);
        getCur(cur.right,list);
    }
}
