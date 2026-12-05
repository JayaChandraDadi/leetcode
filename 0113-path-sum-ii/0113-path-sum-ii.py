# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        st = []
        sum1 = 0
        self.ans = []
        def dfs(root,st,sum1):
            if not root:
                return 
            st.append(root.val)
            sum1+=root.val
            if root.left==None and root.right==None:
                if sum1==targetSum:
                    self.ans.append(st.copy())
                sum1-=root.val
                st.pop()
                return 
            dfs(root.left,st,sum1)
            dfs(root.right,st,sum1)
            st.pop()
        dfs(root,st,sum1)
        return self.ans
        