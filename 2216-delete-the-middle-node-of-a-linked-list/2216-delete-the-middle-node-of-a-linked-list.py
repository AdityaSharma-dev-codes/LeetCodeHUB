# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if not head.next:
            return head.next
        
        f = head.next.next
        s = head.next
        prev = head

        while f and f.next:
            f = f.next.next
            s = s.next
            prev = prev.next
        
        prev.next = s.next

        return head

