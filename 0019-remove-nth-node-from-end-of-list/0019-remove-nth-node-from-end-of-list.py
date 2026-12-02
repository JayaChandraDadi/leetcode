# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        length = 0
        temp = head
        while(temp):
            length+=1
            temp = temp.next
        k = length - n
        if k==0:
            return head.next
        ct = 0
        prev = None
        temp = head
        while(ct!=k):
            prev = temp
            temp = temp.next
            ct+=1
        prev.next = temp.next
        return head