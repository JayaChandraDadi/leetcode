# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(root,min1,max1):
            if not root:
                return True
            elif min1>=root.val or max1<=root.val:
                return False
            return dfs(root.left,min1,root.val) and dfs(root.right,root.val,max1)
        return dfs(root,float('-inf'),float('inf'))