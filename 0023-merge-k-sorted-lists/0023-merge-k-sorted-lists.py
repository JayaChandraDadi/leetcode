# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        pq = []
        n = len(lists)
        dummynode = ListNode(-1)
        tail = dummynode
        for i in range(n):
            temp = lists[i]
            if temp:
                heapq.heappush(pq,(temp.val,i,temp))
        while(pq):
            _,idx,node = heapq.heappop(pq)
            tail.next = node
            tail = tail.next
            if node.next:
                heapq.heappush(pq,(node.next.val,idx,node.next))
        return dummynode.next