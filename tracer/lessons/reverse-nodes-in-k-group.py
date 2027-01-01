LESSON = {
    "problem": "Given a linked list and a number k, reverse the nodes k at a time. If fewer than k nodes are left at the end, leave them as they are. Change the links, not the values.",
    "example": "1 → 2 → 3 → 4 → 5 → 6 → 7, k = 3\nAnswer: 3 → 2 → 1 → 6 → 5 → 4 → 7",
    "hints": [
        "You already know how to reverse a whole linked list. What changes if you stop after k nodes?",
        "After reversing one group, two links need repair: the one coming into the group and the one going out of it.",
        "Keep a pointer to the node just before the group. The group's old first node becomes its last, so it is the 'before' node for the next group.",
    ],
    "slow": "Copy the values into an array, reverse each block of k, and write them back. It needs O(n) extra memory and changes values, not links.",
    "insight": "Count the nodes first, so you know how many full groups there are. For each group, do the ordinary three-pointer reversal k times, then reconnect both ends. A dummy node in front means the first group is no special case.",
    "time": "O(n): one pass to count and one to reverse.",
    "memory": "O(1): only a few pointers.",
    "pattern": "Reverse a fixed-length section in place, then stitch it back.",
    "spot": "You must rearrange a linked list in blocks without using extra memory.",
    "related": ["reverse-a-linked-list", "reorder-linked-list", "merge-k-sorted-linked-lists"],
}

ARGS = [{"__list": [1, 2, 3, 4, 5, 6, 7]}, 3]
EXPECT = [3, 2, 1, 6, 5, 4, 7]
VIEW = {"hide": ["head", "curr"]}


class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next
        before = dummy
        say(f"There are {count} nodes. dummy sits in front, and before marks the node just ahead of the next group.")
        while count >= k:
            first = before.next
            previous = None
            current = first
            say(f"{count} nodes left, so there is a full group of {k}. It starts at {first.val}.")
            for i in range(k):
                following = current.next
                current.next = previous
                previous = current
                current = following
                say(f"Point {previous.val} backwards. following saved the rest of the list first.")
            before.next = previous
            say(f"Connect the front: {before.val if before is not dummy else 'dummy'} now points to {previous.val}, the group's new first node.")
            first.next = current
            say(f"Connect the back: {first.val} was first and is now last, so it points to the rest of the list.")
            before = first
            count -= k
        say(f"Only {count} left, fewer than {k}, so they stay as they are. Return dummy.next.")
        return dummy.next
