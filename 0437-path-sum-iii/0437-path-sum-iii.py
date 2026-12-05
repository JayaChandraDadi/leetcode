# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        self.ans = 0
        def dfs(root,sum1,hashmap):
            if not root:
                return
            sum1+=root.val
            if sum1==targetSum:
                self.ans+=1
            rem = sum1 - targetSum
            if rem in hashmap:
                self.ans+=hashmap[rem]
            if sum1 not in hashmap:
                hashmap[sum1] = 0
            hashmap[sum1]+=1
            dfs(root.left,sum1,hashmap)
            dfs(root.right,sum1,hashmap)
            hashmap[sum1]-=1
        dfs(root,0,{})
        return self.ans