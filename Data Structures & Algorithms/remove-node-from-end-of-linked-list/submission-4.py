# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        itr = head
        size = 0
        while itr:
            itr = itr.next
            size += 1

        count = 0
        rmv = size - n
        # print('size', size, rmv)
        if rmv == 0:
            head = head.next
            return head
        # print('lol')
        itr = head
        while itr:
            if count == rmv-1:
                itr.next = itr.next.next
                # print(f'skipping {itr.val}')
                break
            itr = itr.next
            count += 1
        itr = head

        # while itr:
        #     print(itr.val,'->')
        #     itr = itr.next
        return head

        # dummy = ListNode()
        # dummy.next = head
        # l = dummy
        # r = head

        # while n > 0 and r:
        #     r = r.next
        #     n -= 1
        # if not r:
        #     return head.next
        # while r:
        #     l = l.next
        #     r = r.next
        
        # l.next = l.next.next
        # return dummy.next
       