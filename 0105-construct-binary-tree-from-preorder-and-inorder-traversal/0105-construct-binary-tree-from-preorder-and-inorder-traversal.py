# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        self.hashmap = {}
        n = len(inorder)
        for i in range(n):
            self.hashmap[inorder[i]] = i
        def dfs(instart,inend,prestart,preend,preorder,inorder):
            if instart>inend or prestart>preend:
                return None
            inindex = self.hashmap[preorder[prestart]]
            node = TreeNode(preorder[prestart])
            numsleft = inindex - instart
            node.left = dfs(instart,inindex-1,prestart+1,prestart+numsleft,preorder,inorder)
            node.right = dfs(inindex+1,inend,prestart+1+numsleft,preend,preorder,inorder)
            return node
        return dfs(0,n-1,0,n-1,preorder,inorder)