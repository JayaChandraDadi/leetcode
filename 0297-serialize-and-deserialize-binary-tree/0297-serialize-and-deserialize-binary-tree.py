# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Codec:
    def serialize(self, root):
        q = deque()
        q.append(root)
        res = ''
        while(q):
            n = len(q)
            for i in range(n):
                node = q.popleft()
                if node==None:
                    res+='#' + ','
                    continue
                else:
                    res+=str(node.val) + ','
                q.append(node.left)
                q.append(node.right)
        return res
    def deserialize(self, data):
        if data[0]=='#':
            return 
        i = 1
        n = len(data)
        data = data.split(',')
        data = list(data)
        root = TreeNode(int(data[0]))
        q = deque()
        q.append(root)
        while(q and i<n):
            length = len(q)
            node = q.popleft()
            if data[i]!='#' and i<n:
                node.left = TreeNode(int(data[i]))
                q.append(node.left)
            i+=1
            if data[i]!='#' and i<n:
                node.right = TreeNode(int(data[i]))
                q.append(node.right)
            i+=1
        return root
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))