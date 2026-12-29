LESSON = {
    "problem": "Two numbers are stored as linked lists, one digit per node, with the digits backwards: the ones digit comes first. Add the two numbers and return the answer as a list in the same backwards form.",
    "example": "4 → 7 → 9 means 974\n8 → 5 means 58\n974 + 58 = 1032\nAnswer: 2 → 3 → 0 → 1",
    "hints": [
        "How do you add two numbers on paper? Which digit do you start with?",
        "The lists already begin at the ones digit, so you can walk both together. What do you do when a column adds up to 10 or more?",
        "Keep a carry. Keep looping while either list has digits left, or the carry is not zero.",
    ],
    "slow": "Turn each list into an integer, add them, and split the result back into digits. In Python it works, but it skips what the question is testing, and in many languages a long list overflows the number type.",
    "insight": "Backwards digits are exactly the order you add in by hand. Add one column at a time, write the last digit into a new node, and carry the rest forward.",
    "time": "O(m + n): one pass over the longer list, plus at most one extra node.",
    "memory": "O(1) extra, not counting the answer list.",
    "pattern": "Dummy head plus a carry, looping until everything is used up.",
    "spot": "You build a new list digit by digit, and the inputs may have different lengths.",
    "related": ["merge-two-sorted-linked-lists", "reverse-a-linked-list", "copy-linked-list-with-random-pointer"],
}

ARGS = [{"__list": [4, 7, 9]}, {"__list": [8, 5]}]
EXPECT = [2, 3, 0, 1]
NEW_ROW = 2  # the answer list is drawn under the two inputs
VIEW = {}


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = tail = ListNode(0)
        carry = 0
        say("dummy is a placeholder in front of the answer, so the first digit needs no special case.")
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v1 + v2 + carry
            say(f"Add one column: {v1} + {v2} + carry {carry} = {total}. A list that has run out counts as 0.")
            carry = total // 10
            tail.next = ListNode(total % 10)
            tail = tail.next
            say(f"Write {total % 10} into a new node and carry {carry} to the next column.")
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        say("Both lists are used up and nothing is left to carry. Return everything after dummy.")
        return dummy.next
