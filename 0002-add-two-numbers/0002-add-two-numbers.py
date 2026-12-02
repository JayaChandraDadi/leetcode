# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        temp1 = l1
        temp2 = l2
        carry = 0
        dummynode = ListNode(-1)
        tail = dummynode
        while(temp1 and temp2):
            sum1 = temp1.val + temp2.val + carry
            remainder = sum1%10
            carry = sum1//10
            newnode = ListNode(remainder)
            tail.next = newnode
            tail = tail.next
            temp1 = temp1.next
            temp2 = temp2.next
        while(temp1):
            sum1 = temp1.val + carry
            remainder = sum1%10
            carry = sum1//10
            newnode = ListNode(remainder)
            tail.next = newnode
            tail = tail.next
            temp1 = temp1.next
        while(temp2):
            sum1 = temp2.val + carry
            remainder = sum1%10
            carry = sum1//10
            newnode = ListNode(remainder)
            tail.next = newnode
            tail = tail.next
            temp2 = temp2.next
        if carry!=0:
            newnode = ListNode(carry)
            tail.next = newnode
        return dummynode.next
        