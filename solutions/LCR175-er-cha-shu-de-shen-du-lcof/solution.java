/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode(int x) { val = x; }
 * }
 */
class Solution {
    public int maxDepth(TreeNode root) {
        if(root==null)return 0;
        int res=0;
        List<TreeNode> queue=new LinkedList<>(){{add(root);}},tmp;
        while(!queue.isEmpty()){
            tmp=new LinkedList<>();
            for(TreeNode node:queue){
                if(node.left!=null)tmp.add(node.left);
                if(node.right!=null)tmp.add(node.right);
            }
            queue=tmp;
            res++;
        }
        return res;
    }
}
