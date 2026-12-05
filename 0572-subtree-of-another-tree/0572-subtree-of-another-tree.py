# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def find(root1,root2):
            if root1==None and root2==None:
                return True
            if root1!=None and root2==None:
                return False
            if root1==None and root2!=None:
                return False
            if root1.val!=root2.val:
                return False
            return find(root1.left,root2.left) and find(root1.right,root2.right)
        def traverse(root,subroot):
            if not root:
                return False
            if root.val==subroot.val and find(root,subroot):
                return True
            left = traverse(root.left,subroot)
            right = traverse(root.right,subroot)
            return left or right
        return traverse(root,subRoot)