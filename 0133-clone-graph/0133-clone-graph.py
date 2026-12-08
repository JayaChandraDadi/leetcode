"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return 
        hashmap = {}
        newhead = Node(node.val)
        q = deque()
        q.append((node,newhead))
        hashmap[node] = newhead
        while(q):
            node,newnode = q.popleft()
            for nei in node.neighbors:
                if nei not in hashmap:
                    new_nei = Node(nei.val)
                    hashmap[nei] = new_nei
                    q.append((nei,new_nei))
                newnode.neighbors.append(hashmap[nei])            
        return newhead
