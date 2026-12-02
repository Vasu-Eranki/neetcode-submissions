# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head 
        fast = head.next 
        # find midpoint 
        while(fast and fast.next):
            fast = fast.next.next 
            slow = slow.next 
        primary = slow.next 
        first_half = slow
        first_half.next = None
        prev = None
        # reverse latter half 
        while(primary):
            primary_next = primary.next 
            primary.next = prev 
            prev = primary 
            primary = primary_next
        second_half = prev
        first_half = head
        while(second_half):
            first_half_next = first_half.next 
            secondary_half_next = second_half.next 
            first_half.next = second_half 
            second_half.next = first_half_next 
            first_half = first_half_next 
            second_half = secondary_half_next



        
        