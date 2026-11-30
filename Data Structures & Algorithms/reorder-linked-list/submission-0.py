# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        cur = head
        prev = None
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
            if not cur:
                return prev
        return cur



    def reorderList(self, head: Optional[ListNode]) -> None:
        #p1 ends at half or 3/5 (ceil)
        if not head or not head.next:
            return
        # [1, 2]
        mid = head
        end = head
        while end.next and end.next.next:
            end = end.next
            end = end.next
            mid = mid.next
        head2 = self.reverse(mid.next)
        mid.next = None
        
        dummy = ListNode()
        d = dummy
        cur1 = head
        cur2 = head2
        while cur2:
            next1, next2 = cur1.next, cur2.next
            d.next = cur1
            d = d.next
            d.next = cur2
            d = d.next
            cur1 = next1
            cur2 = next2
        if cur1:
            d.next = cur1
        return






        
        
         
        
        