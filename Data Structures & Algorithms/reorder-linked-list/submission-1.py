# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow = fast = head
        mid = None

        while fast and fast.next:
            fast = fast.next.next
            mid = slow
            slow = slow.next
        
        if not mid:
            return
            
        mid.next = None

        curr = head
        list1 = head.next
        list2 = self._reverseList(slow)

        while list1 and list2:
            curr.next = list2
            list2 = list2.next
            curr = curr.next

            curr.next = list1
            list1 = list1.next
            curr = curr.next
        
        if list2:
            curr.next = list2
            
    @staticmethod
    def _reverseList(head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head
        prev = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        
        return prev
     