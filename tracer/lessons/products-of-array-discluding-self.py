LESSON = {
    "problem": "You get a list of numbers. For each position, return the product of all the other numbers. Do it without using division.",
    "example": "numbers = [1, 2, 4, 6]\nAnswer: [48, 24, 12, 8]\nPosition 0: 2 × 4 × 6 = 48",
    "hints": [
        "\"All the others\" can be split into two groups. Which two?",
        "For each position you need the product of everything on its left and everything on its right. Can you build those as you walk?",
        "Go left to right storing the product so far, then right to left multiplying in the product from that side.",
    ],
    "slow": "For every position, multiply all the other numbers again. The same multiplications are repeated over and over.",
    "insight": "The answer at a position is (product of everything on the left) × (product of everything on the right). One pass from each end collects both.",
    "time": "O(n): two passes.",
    "memory": "O(1) extra, not counting the answer list.",
    "pattern": "Prefix and suffix products.",
    "spot": "Each answer depends on everything before and after a position.",
    "related": ["trapping-rain-water", "two-integer-sum", "buy-and-sell-crypto"],
}

ARGS = [[1, 2, 4, 6]]
EXPECT = [48, 24, 12, 8]
VIEW = {"ptr": {"nums": ["i"], "answer": ["i"]}}


class Solution:
    def productExceptSelf(self, nums):
        answer = [1] * len(nums)
        say("Start the answer with all 1s. First pass: left to right.")
        left = 1
        for i in range(len(nums)):
            answer[i] = left
            say(f"Everything left of position {i} multiplies to {left}. Write that down.")
            left *= nums[i]
        say("Second pass: right to left, multiplying in what is on the other side.")
        right = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= right
            say(f"Everything right of position {i} multiplies to {right}. The answer here is {answer[i]}.")
            right *= nums[i]
        say("Both sides are combined at every position. Done.")
        return answer
