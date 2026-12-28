LESSON = {
    "problem": "A linked list is a chain of nodes: each one holds a value and an arrow to the next. You are given the first node. Turn every arrow around and return the new first node.",
    "example": "Before: 0 → 1 → 2 → 3\nAfter:  3 → 2 → 1 → 0",
    "hints": [
        "You only need to change arrows. The nodes themselves can stay where they are.",
        "Once you turn a node's arrow backwards, you lose the way forward. What must you save first?",
        "Keep three names: the node before (prev), the node you are on (curr), and the next one, saved before you change anything.",
    ],
    "slow": "Copy every value into a normal list, then write the values back in reverse order. It works, but needs a second copy of the data and never practises moving arrows.",
    "insight": "Walk the chain once and flip one arrow at a time. Before flipping, save the next node, otherwise the rest of the chain is lost.",
    "time": "O(n): each node is visited once.",
    "memory": "O(1): only three names are used, however long the list is.",
    "pattern": "Save next, redirect the arrow, step forward.",
    "spot": "A linked list problem that asks you to reorder or reverse nodes without making new ones.",
    "related": ["reorder-linked-list", "merge-two-sorted-linked-lists", "remove-node-from-end-of-linked-list"],
}

ARGS = [{"__list": [0, 1, 2, 3], "cycle": None}]
EXPECT = [3, 2, 1, 0]
VIEW = {}


class Solution:
    def reverseList(self, head):
        prev = None
        curr = head
        say("curr is the node we are working on. prev is the part already reversed, which is nothing so far.")
        while curr:
            nxt = curr.next
            say(f"Save the node after {curr.val} as nxt, so we can still reach it.")
            curr.next = prev
            say(f"Turn the arrow of {curr.val} backwards, to point at " + (f"{prev.val}." if prev else "nothing: it will be the last node."))
            prev = curr
            curr = nxt
            say(f"Step forward: prev is now {prev.val}" + (f" and curr is {curr.val}." if curr else " and curr has run off the end."))
        say(f"Every arrow is turned. prev ({prev.val}) is the new first node, so return it.")
        return prev
