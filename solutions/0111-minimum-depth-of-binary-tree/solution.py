# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        ans=inf
        def dfs(node: Optional[TreeNode],cnt:int)->None:
            nonlocal ans
            if node is None or (cnt := cnt+1)>= ans:
                return
            if node.left == node.right:
                ans=cnt
                return 
            dfs(node.left,cnt)
            dfs(node.right,cnt)
        dfs(root,0)
        return ans if root else 0
