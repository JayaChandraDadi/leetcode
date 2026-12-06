# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def dfs(self,root,temp):
        if not root:
            return None
        root.left = self.dfs(root.left,temp)
        root.right = self.dfs(root.right,temp)
        if root.val in temp:
            if root.left:
                self.ans.append(root.left)
            if root.right:
                self.ans.append(root.right)
            return None
        return root
    def delNodes(self, root: Optional[TreeNode], to_delete: List[int]) -> List[TreeNode]:
        temp = set(to_delete)
        self.ans = []
        root = self.dfs(root,temp)
        if root:
            self.ans.append(root)
        return self.ans