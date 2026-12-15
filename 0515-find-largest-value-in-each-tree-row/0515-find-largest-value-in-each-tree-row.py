# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        q = deque()
        q.append(root)
        ans = []
        while(q):
            n = len(q)
            maxi = float('-inf')
            for i in range(n):
                node = q.popleft()
                maxi = max(maxi,node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(maxi)
        return ans
