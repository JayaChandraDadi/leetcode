"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        temp = head
        while(temp):
            NewNode = Node(temp.val)
            NewNode.next = temp.next
            temp.next = NewNode
            temp = temp.next.next
        temp = head
        while(temp):
            newnode = temp.next
            oldrandom = temp.random
            if oldrandom:
                newnode.random = oldrandom.next
            temp = temp.next.next
        newhead = head.next
        temp = head
        while(temp):
            newnode = temp.next
            front = newnode.next
            if front:
                newnode.next = front.next
            temp.next = front
            temp = temp.next
        return newhead
