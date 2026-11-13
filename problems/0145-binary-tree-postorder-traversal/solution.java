class Solution {
    public List<Integer> postorderTraversal(TreeNode root) {
        List<Integer> list=new ArrayList<>();
        sort(root,list);
        return list;
    }
    public void sort(TreeNode root,List<Integer> list){
        if(root==null)
        return;
        sort(root.left,list);
        sort(root.right,list); 
        list.add(root.val);
    }
}
