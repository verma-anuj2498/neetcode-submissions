LESSON = {
    "problem": "Each node in a linked list has the usual next arrow and a second, random arrow that can point to any node or to nothing. Build a completely separate copy with the same values and the same arrows.",
    "example": "3 → 7 → 4 → 5\nrandom arrows: 3 → nothing, 7 → 5, 4 → 3, 5 → 7\nAnswer: four new nodes wired the same way, never pointing back at the old ones",
    "hints": [
        "Why can't you copy both arrows while walking the list once? Where might a random arrow point?",
        "It may point to a node you have not copied yet. Could you create all the nodes first?",
        "Keep a dictionary from each original node to its copy. Make the copies in one pass and connect them in a second.",
    ],
    "slow": "For every random arrow, count how far along the list its target is, then walk the same distance in the copy. That takes O(n²) time.",
    "insight": "A dictionary answers \"which new node stands for this old one?\" at once. When every copy already exists, each arrow is a single lookup.",
    "time": "O(n): two passes over the list.",
    "memory": "O(n) for the dictionary.",
    "pattern": "Map originals to copies, then connect.",
    "spot": "You must clone a structure whose pointers jump around.",
    "related": ["reverse-a-linked-list", "linked-list-cycle-detection", "two-integer-sum"],
}

ARGS = [{"__list": [3, 7, 4, 5], "random": [None, 3, 0, 1]}]
EXPECT = [[3, None], [7, 3], [4, 0], [5, 1]]
VIEW = {}
INPUT = "3 → 7 → 4 → 5, random pointers to positions [null, 3, 0, 1]"


def run(solution, head):
    result = solution.copyRandomList(head)
    old, node = [], head
    while node:
        old.append(node)
        node = node.next
    new, node = [], result
    while node:
        assert node not in old and (node.random is None or node.random not in old)
        new.append(node)
        node = node.next
    return [[n.val, None if n.random is None else new.index(n.random)] for n in new]


class Solution:
    def copyRandomList(self, head):
        copies = {None: None}
        say("copies will pair each original node with its new twin. Nothing pairs with nothing.")
        node = head
        while node:
            copies[node] = Node(node.val)
            say(f"Pass 1: make a twin of {node.val}, shown as {node.val}′. It has no arrows yet.")
            node = node.next
        node = head
        say("Every twin now exists. Go back to the start and connect them.")
        while node:
            copy = copies[node]
            copy.next = copies[node.next]
            say(f"Pass 2: {node.val}′ gets the same next arrow as {node.val}, but aimed at a twin.")
            copy.random = copies[node.random]
            say(f"Look up where {node.val} points at random, and aim {node.val}′ at that node's twin.")
            node = node.next
        say("The twins are fully wired. Return the twin of the head.")
        return copies[head]
