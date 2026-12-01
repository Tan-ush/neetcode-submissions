# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # 1 
        # 9 9 9 9
        # 0 0 0 0 1
        dig = 0
        total = 0
        l1_flag = 0
        head = l1
        last_l1 = None
        while l1 or l2:
            total += dig
            dig = 0

            if l1 and not l1_flag:
                total += l1.val
            else:
                l1_flag = 1

            if l2:
                total += l2.val

            if total >= 10:
                dig = 1
                total = total - 10

            if l1:
                l1.val = total
                if not l1.next:
                    last_l1 = l1
                l1 = l1.next
                if l2:
                    l2 = l2.next
            elif l2:
                last_l1.next = l2
                l2.val = total
                last_l1 = l2
                l2 = l2.next

            total = 0
    
        if dig:
            last_l1.next = ListNode(1)
            
        return head    
            

            



        