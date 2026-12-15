# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        nodes = []
        for list1 in lists:
            while list1:
                nodes.append(list1.val)
                list1 = list1.next
        nodes.sort()

        for node in nodes:
            cur.next = ListNode(node)
            cur = cur.next
        return dummy.next
            