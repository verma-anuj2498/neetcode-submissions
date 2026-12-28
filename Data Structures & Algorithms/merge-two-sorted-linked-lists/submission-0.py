# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail=tail.next
        
        tail.next = list1 or list2
        return dummy.next

        # curr1 = list1
        # curr2 = list2
        # while curr1 or curr2:
        #     if curr1.val <= curr2.val:
        #         temp1 = curr1.next
        #         curr1.next = curr2
        #         temp2 = curr2.next
        #         curr2.next = temp1

        #     else:
        #         temp2 = curr2.next
        #         curr2.next = curr1
        #         temp1 = curr1.next
        #         curr1.next = temp2


        