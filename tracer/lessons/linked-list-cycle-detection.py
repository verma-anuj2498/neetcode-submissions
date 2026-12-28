LESSON = {
    "problem": 'In a linked list, each node points to the next. Does following the arrows ever bring you back to a node you have already visited?',
    "example": '1 → 2 → 3 → 4, and 4 points back to 2\nAnswer: True',
    "hints": ['How would you know you had been somewhere before?', 'Imagine two runners on a track, one twice as fast.', 'Move slow one step and fast two. If they meet, there is a loop.'],
    "slow": 'Remember every visited node in a set. It works, but uses O(n) memory.',
    "insight": 'On a loop the faster runner gains one step each turn, so it must land on the slower one. Without a loop it simply reaches the end.',
    "time": 'O(n).',
    "memory": 'O(1).',
    "pattern": 'Slow and fast pointers.',
    "spot": 'Loops, or finding the middle of a list.',
    "related": ['reorder-linked-list', 'remove-node-from-end-of-linked-list', 'reverse-a-linked-list'],
}

ARGS = [{"__list": [1, 2, 3, 4], "cycle": 1}]
EXPECT = True
VIEW = {}


class Solution:
    def hasCycle(self, head):
        slow = fast = head
        say("Both pointers start at the head.")
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            say(f"slow moves one step to {slow.val}, fast moves two to {fast.val if fast else 'the end'}.")
            if slow == fast:
                say("They are on the same node, so there is a loop.")
                return True
        say("fast reached the end, so there is no loop.")
        return False
