# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sumList = ListNode()

        cur = sumList
        carry = 0

        while l1 or l2:
            if l1:
                v1 = l1.val
            else:
                v1 = 0
            if l2:
                v2 = l2.val
            else:
                v2 = 0
            
            v3 = v1 + v2 + carry
            if v3 >= 10:
                v3 = v3 - 10
                carry = 1
            else:
                carry = 0
            
            cur.next = ListNode(v3)
            cur = cur.next
            if l1:
                l1 = l1.next
            else:
                l1 = None
            if l2:
                l2 = l2.next
            else:
                l2 = None

        if carry == 1:
            cur.next = ListNode(carry)
        

        return sumList.next