import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        # size = len(lists)
        for i, node in enumerate(lists):
            # head = lists[i]
            if node:
                heapq.heappush(heap, (node.val, i, node))
            # print(head.val)
        dummy = tail = ListNode()
        while heap:
            val, i, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap,(node.next.val, i, node.next))
            
        return dummy.next
