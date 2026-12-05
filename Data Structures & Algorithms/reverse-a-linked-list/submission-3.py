# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        arr = None
        while cur:
            nxt = cur.next
            cur.next = arr
            arr = cur
            
            cur = nxt
        return arr
