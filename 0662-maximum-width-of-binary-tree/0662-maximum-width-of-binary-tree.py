# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        q = deque()
        q.append((root,1))
        maxwidth = 0
        while(q):
            _,first_index = q[0]
            n = len(q)
            for _ in range(n):
                node,index = q.popleft()
                if node.left:
                    q.append((node.left,2*index))
                if node.right:
                    q.append((node.right,2*index+1))
            maxwidth = max(maxwidth,index - first_index + 1)
        return maxwidth
