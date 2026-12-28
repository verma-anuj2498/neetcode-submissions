# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l=r=head
        while r and r.next:
            l=l.next
            r=r.next.next
        
        l1 = head
        l2 = l.next
        l.next = None
        # print('l1:')
        curr_l1 = l1
        while curr_l1:
            # print(curr_l1.val)
            curr_l1 = curr_l1.next
        
        # print('\nl2:')
        curr_l2 = l2
        while curr_l2:
            # print(curr_l2.val)
            curr_l2 = curr_l2.next

        # print('reversing l2')
        prev = None
        curr = l2
        nex = l2

        while curr:
            # print('curr val', curr.val)
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex
        
        # print('reversed l2:')
        curr_l2 = prev
        while curr_l2:
            # print(curr_l2.val)
            curr_l2 = curr_l2.next
        
        cur_l1, cur_l2 = head, prev

        while cur_l2:
            tmp1, tmp2 = cur_l1.next, cur_l2.next
            cur_l1.next = cur_l2
            cur_l2.next = tmp1
            cur_l1 = tmp1
            cur_l2 = tmp2
        

