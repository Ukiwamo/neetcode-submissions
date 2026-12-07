# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #半分を探して割る
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        first = head
        
        #後半をreverseする
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        #交互に追加する
        while prev:
            tmp1, tmp2 = first.next, prev.next
            first.next = prev
            prev.next = tmp1
            first, prev = tmp1, tmp2



