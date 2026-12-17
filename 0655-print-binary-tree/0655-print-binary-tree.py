# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def dfs(self,root):
        if not root:
            return 0
        leftheight = self.dfs(root.left)
        rightheight = self.dfs(root.right)
        return 1 + max(leftheight,rightheight)
    def printTree(self, root: TreeNode | None) -> list[list[str]]:
        m = self.dfs(root)
        height = m - 1
        n = (2)**(height + 1) - 1
        matrix = [['']*n for _ in range(m)]
        q = deque()
        q.append((0,(n-1)//2,root))
        while(q):
            r,c,node = q.popleft()
            matrix[r][c] = str(node.val)
            if node.left:
                q.append((r+1,c-(2**(height - r - 1)),node.left))
            if node.right:
                q.append((r+1,c+(2**(height - r - 1)),node.right))
        return matrix