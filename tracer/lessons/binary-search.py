LESSON = {
    "problem": "You get a list of numbers sorted from smallest to largest, and a target. Return the position of the target, or -1 if it is not there. It must stay fast even for a huge list.",
    "example": "numbers = [-1, 0, 2, 4, 6, 8, 10], target = 8\nAnswer: 5, because 8 is at position 5 (counting from 0)",
    "hints": [
        "The list is sorted. If you look at one number in the middle, what do you learn about all the others?",
        "After one look you can throw away half the list. How do you keep track of the half that is left?",
        "Keep two positions, start and end. Check the middle, then move start or end past it. Stop when they cross.",
    ],
    "slow": "Check the numbers one by one from the left. It works, but it ignores that the list is sorted: a million numbers can take a million checks.",
    "insight": "Look in the middle. If that number is too big, the target can only be to the left; if too small, only to the right. Each look removes half of what is left, so a million numbers need only about 20 looks.",
    "time": "O(log n): doubling the size of the list adds just one more step.",
    "memory": "O(1): only three positions are stored, whatever the size of the list.",
    "pattern": "Binary search: keep a range that must contain the answer, and halve it.",
    "spot": "The data is sorted, or you can ask a yes/no question that flips only once from no to yes.",
    "related": ["search-2d-matrix", "eating-bananas", "find-target-in-rotated-sorted-array"],
}

ARGS = [[-1, 0, 2, 4, 6, 8, 10], 8]
EXPECT = 5
VIEW = {"ptr": {"nums": ["start", "mid", "end"]}, "win": {"nums": ["start", "end"]}}


class Solution:
    def search(self, nums, target):
        start, end = 0, len(nums) - 1
        say(f"The target {target} could be anywhere, so the range is the whole list: positions {start} to {end}.")
        while start <= end:
            mid = (start + end) // 2
            say(f"Look at the middle of the range: position {mid} holds {nums[mid]}.")
            if nums[mid] == target:
                say(f"That is the target. The answer is position {mid}.")
                return mid
            if nums[mid] > target:
                end = mid - 1
                say(f"Too big. Everything from position {mid} rightwards is also too big, so the range now ends at {end}.")
            else:
                start = mid + 1
                say(f"Too small. Everything up to position {mid} is also too small, so the range now starts at {start}.")
        say("The range is empty, so the target is not in the list. Return -1.")
        return -1
