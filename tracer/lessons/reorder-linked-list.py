LESSON = {
    "problem": 'Rearrange a list so that it goes: first, last, second, second from last, and so on. Move nodes, not values.',
    "example": '2 → 4 → 6 → 8 → 10\nAnswer: 2 → 10 → 4 → 8 → 6',
    "hints": ['You need to walk the second half backwards.', 'Split the list in the middle.', 'Find the middle, reverse the second half, then weave the two halves together.'],
    "slow": 'Put the nodes into a normal list and relink them using two indexes. Simple, but O(n) extra memory.',
    "insight": 'Three small tools you already know, used in turn: fast and slow pointers, list reversal, and merging.',
    "time": 'O(n).',
    "memory": 'O(1).',
    "pattern": 'Split, reverse, merge.',
    "spot": 'A list order that alternates from both ends.',
    "related": ['reverse-a-linked-list', 'linked-list-cycle-detection', 'merge-two-sorted-linked-lists'],
}

ARGS = [{"__list": [2, 4, 6, 8, 10]}]
EXPECT = [2, 10, 4, 8, 6]
VIEW = {}


def run(solution, head):
    solution.reorderList(head)
    values, node = [], head
    while node:
        values.append(node.val)
        node = node.next
    return values


INPUT = "2 → 4 → 6 → 8 → 10"


class Solution:
    def reorderList(self, head):
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        say(f"Step 1: find the middle with slow and fast pointers. It is {slow.val}.")
        second = slow.next
        slow.next = None
        say("Cut the list into two halves.")
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
            say(f"Step 2: reverse the second half. Turn the arrow of {prev.val}.")
        first, second = head, prev
        while second:
            after_first, after_second = first.next, second.next
            first.next = second
            second.next = after_first
            say(f"Step 3: place {second.val} right after {first.val}.")
            first, second = after_first, after_second
        say("The halves are woven together.")
