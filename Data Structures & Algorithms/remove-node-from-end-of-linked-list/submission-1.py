# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        list_length = self._getListLength(head)
        target = (list_length - n) + 1

        prev = None
        curr = head
        while curr:
            if target == 1:
                next_node = curr.next
                if prev:
                    prev.next = next_node
                else:
                    head = curr.next
                curr.next = None
            prev = curr
            curr = curr.next
            target -= 1
        
        return head


    @staticmethod
    def _getListLength(node: ListNode) -> int:
        count = 0
        while node:
            node = node.next
            count += 1
        
        return count