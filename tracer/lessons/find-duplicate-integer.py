LESSON = {
    "problem": "An array of n + 1 numbers holds only values from 1 to n, so at least one value must appear twice. Exactly one value repeats. Find it without changing the array and using only constant extra memory.",
    "example": "nums = [1, 3, 4, 2, 2]\nAnswer: 2",
    "hints": [
        "A set solves it quickly. What does the constant-memory rule forbid?",
        "Treat each value as an arrow: from position i, jump to position nums[i]. What happens if two positions point to the same place?",
        "The repeated value is where a loop begins. Use a slow and a fast pointer to find that entrance.",
    ],
    "slow": "Remember every number in a set and stop at the first one you have already seen. That is O(n) time but also O(n) memory, which the problem does not allow.",
    "insight": "Start at position 0 and keep jumping to the value you find. No value is 0, so you never return to the start, and you must end up in a loop. Two different positions lead into the loop's entrance, so the entrance number is the duplicate. Floyd's two pointers find it.",
    "time": "O(n): each phase takes at most a couple of rounds of the path.",
    "memory": "O(1): just two positions.",
    "pattern": "Slow and fast pointers on an array read as a linked list.",
    "spot": "Values are also valid positions, and you may not use extra memory.",
    "related": ["linked-list-cycle-detection", "duplicate-integer", "longest-consecutive-sequence"],
}

NUMS = [1, 3, 4, 2, 2]
# The second argument only draws the path 0 → 1 → 3 → 2 → 4 → back to 2.
ARGS = [NUMS, {"__list": [0, 1, 3, 2, 4], "cycle": 3}]
INPUT = "[1, 3, 4, 2, 2]"
EXPECT = 2
VIEW = {"ptr": {"nums": ["slow", "fast"]}, "hide": ["at"], "title": "the path: each position points to the value stored in it"}
PLACE = {}


def run(solution, nums, head):
    node = head
    while node.val not in PLACE:
        PLACE[node.val] = node
        node = node.next
    return solution.findDuplicate(nums)


def at(slow, fast):
    return {"🐢 slow": PLACE[slow], "🐇 fast": PLACE[fast]}


class Solution:
    def findDuplicate(self, nums):
        slow = fast = 0
        say("Both runners start at position 0.", **at(slow, fast))
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            say(f"Phase 1: slow jumps once to {slow}, fast jumps twice to {fast}.", **at(slow, fast))
            if slow == fast:
                break
        say(f"They met at {slow}, so both are inside the loop. This meeting point is not always the answer.", **at(slow, fast))
        slow = 0
        say("Phase 2: send slow back to the start. Now both move one jump at a time.", **at(slow, fast))
        while True:
            slow = nums[slow]
            fast = nums[fast]
            say(f"slow is at {slow}, fast is at {fast}.", **at(slow, fast))
            if slow == fast:
                say(f"They meet at the loop's entrance. Two arrows lead into {slow}, so {slow} appears twice.", **at(slow, fast))
                return slow
