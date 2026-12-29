LESSON = {
    "problem": "You get several linked lists, each already sorted. Merge them all into one sorted list.",
    "example": "1 → 4 → 5\n1 → 3\n2 → 6\nAnswer: 1 → 1 → 2 → 3 → 4 → 5 → 6",
    "hints": [
        "Where can the smallest remaining value be?",
        "Only at the front of one of the lists. How could you find the smallest of those fronts without checking all k every time?",
        "Keep the front node of each list in a min-heap. After taking one out, push the node that follows it.",
    ],
    "slow": "Collect every value into an array, sort it and build a new list: O(N log N) time for N nodes. It ignores that each list is already sorted.",
    "insight": "A min-heap holds at most one node per list, so finding the next smallest costs only O(log k). Each entry is (value, list number, node). The list number settles ties, so Python never tries to compare two nodes.",
    "time": "O(N log k): every node goes into the heap once and comes out once.",
    "memory": "O(k) for the heap.",
    "pattern": "Min-heap over the fronts of k sorted sources.",
    "spot": "Several sorted inputs, and you need them in one order, or the next smallest again and again.",
    "related": ["merge-two-sorted-linked-lists", "top-k-elements-in-list", "add-two-numbers"],
}

# cols places each node where it ends up in the answer, so the merged list reads left to right.
ARGS = [[{"__list": [1, 4, 5], "cols": [0, 4, 5]}, {"__list": [1, 3], "cols": [1, 3]}, {"__list": [2, 6], "cols": [2, 6]}]]
INPUT = "[1 → 4 → 5, 1 → 3, 2 → 6]"
EXPECT = [1, 1, 2, 3, 4, 5, 6]
VIEW = {"ptr": {"heap": []}, "hide": ["lists", "head"]}


class Solution:
    def mergeKLists(self, lists):
        heap = []
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))
                say(f"Push the front of list {i}: (value {head.val}, list {i}, node).")
        dummy = tail = ListNode()
        say("The smallest entry is always first in the heap. dummy is a placeholder in front of the answer.")
        while heap:
            val, i, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            say(f"Pop the smallest, {val} from list {i}, and attach it to the answer.")
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
                say(f"List {i} has more, so push its next node, {node.next.val}.")
        say("The heap is empty, so every node has been used. Return everything after dummy.")
        return dummy.next
