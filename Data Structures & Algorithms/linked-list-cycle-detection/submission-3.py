# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if fast == slow:
                return True
        return False


        # if head is None or head.next is None:
        #     return False

        # slow = head
        # fast = head.next
        # while slow != fast or fast:
        #     if slow == fast:
        #         return True
        #     else:
        #         slow = slow.next
        #         if fast and fast.next:
        #             fast = fast.next.next
        #         else:
        #             return False
        # return False


        