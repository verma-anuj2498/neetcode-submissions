LESSON = {
    "problem": 'Two linked lists are each sorted. Join them into one sorted list, reusing the same nodes.',
    "example": '1 → 2 → 4   and   1 → 3 → 5\nAnswer: 1 → 1 → 2 → 3 → 4 → 5',
    "hints": ['Which node must come first?', 'Only the two front nodes are ever candidates.', 'Start from a dummy node, always attach the smaller front node, and attach the leftover at the end.'],
    "slow": 'Copy all values into a normal list, sort it and build a new chain: extra memory and O(n log n).',
    "insight": 'Both lists are sorted, so the next smallest value is always at one of the two fronts. A dummy node saves handling the first node separately.',
    "time": 'O(m + n).',
    "memory": 'O(1).',
    "pattern": 'Dummy head and a tail pointer.',
    "spot": 'Building a linked list piece by piece.',
    "related": ['reverse-a-linked-list', 'reorder-linked-list', 'remove-node-from-end-of-linked-list'],
}

ARGS = [{"__list": [1, 2, 4]}, {"__list": [1, 3, 5]}]
EXPECT = [1, 1, 2, 3, 4, 5]
VIEW = {}


class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode()
        tail = dummy
        say("dummy is a placeholder to build from. tail is the end of the merged list.")
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
            say(f"Attach the smaller front node, {tail.val}.")
        tail.next = list1 or list2
        say("One list is used up, so attach the rest of the other. The result starts after dummy.")
        return dummy.next
