# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next
        
        print('count: ', count)

        before = dummy
        while count >= k:
            first = before.next
            previous = None
            current = first
            for i in range(k):
                following = current.next
                current.next = previous
                previous = current
                current = following
            before.next = previous
            first.next = current
            before = first
            count -= k
        return dummy.next