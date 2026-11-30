# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        pos_n = head
        pos_end = head
        n_away = 0
        total = 0
        while total - n_away != n + 1:
            if not pos_end: return head.next
            total += 1
            pos_end = pos_end.next
        while pos_end:
            pos_end = pos_end.next
            pos_n = pos_n.next
            n_away += 1
            total += 1
        if total == n:
            return head.next
        pos_n.next = pos_n.next.next
        return head
        
        
