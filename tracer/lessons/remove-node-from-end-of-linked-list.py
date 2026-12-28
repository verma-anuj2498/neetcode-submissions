LESSON = {
    "problem": 'Delete the n-th node counting from the end of a linked list, and return the head.',
    "example": '1 → 2 → 3 → 4, n = 2\nAnswer: 1 → 2 → 4',
    "hints": ['You cannot count backwards in a linked list. Can two pointers measure the distance?', 'Keep them n nodes apart.', 'Move one n steps ahead, then move both until the front one falls off. The back one is just before the target.'],
    "slow": 'Count the length in one pass, then walk again to the right place. Correct, but two passes.',
    "insight": 'With a fixed gap between two pointers, when the front one reaches the end the back one is exactly where you need it.',
    "time": 'O(length), in one pass.',
    "memory": 'O(1).',
    "pattern": 'Two pointers with a fixed gap.',
    "spot": 'Anything measured from the end of a list.',
    "related": ['linked-list-cycle-detection', 'reorder-linked-list', 'reverse-a-linked-list'],
}

ARGS = [{"__list": [1, 2, 3, 4]}, 2]
EXPECT = [1, 2, 4]
VIEW = {}


class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        back, front = dummy, head
        say("Add a dummy before the head, so removing the first node needs no special case.")
        for _ in range(n):
            front = front.next
            say("Move front ahead to open the gap.")
        while front:
            back = back.next
            front = front.next
            say("Move both together, keeping the gap.")
        say(f"back is just before the node to remove, which is {back.next.val}.")
        back.next = back.next.next
        say("Point past it. The node is gone from the list.")
        return dummy.next
