# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        q = deque()
        q.append(root)
        ans = 0
        while(q):
            n = len(q)
            for i in range(n):
                if i==0:
                    ans = q[0].val
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return ans