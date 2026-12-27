# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        m = 0
        last = head
        size = 1
        
        while last.next:
            last = last.next
            size += 1
        
        prev = None
        curr = head
        mid = size

        while mid > size // 2:
            curr = curr.next
            mid -= 1
        
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        while last:
            m = max(m, head.val + last.val)
            head = head.next
            last = last.next

        return m