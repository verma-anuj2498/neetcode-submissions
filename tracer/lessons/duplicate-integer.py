LESSON = {
    "problem": "You get a list of numbers. Answer True if any number appears more than once, and False if they are all different.",
    "example": "numbers = [4, 1, 7, 3, 1]\nAnswer: True, because 1 appears twice",
    "hints": [
        "As you read the list from left to right, what would you need to know about each number?",
        "You need to ask \"have I seen this before?\" many times. Which container answers that quickly?",
        "Put each number into a set. If it is already there, you have found a repeat.",
    ],
    "slow": "Compare every number with every other number. It works, but 10,000 numbers means about 50 million comparisons.",
    "insight": "You only need to remember which numbers you have passed. A set does exactly that, and checking whether something is in it is almost instant.",
    "time": "O(n): one pass through the list.",
    "memory": "O(n): if nothing repeats, every number ends up in the set.",
    "pattern": "Use a set to remember what you have seen.",
    "spot": "The question is about repeats, or about whether something appeared earlier.",
    "related": ["is-anagram", "two-integer-sum", "longest-consecutive-sequence"],
}

ARGS = [[4, 1, 7, 3, 1]]
EXPECT = True
VIEW = {"ptr": {"nums": ["i"]}}


class Solution:
    def hasDuplicate(self, nums):
        seen = set()
        say("Start with an empty set called seen.")
        for i, number in enumerate(nums):
            if number in seen:
                say(f"{number} is already in the set, so it is a repeat. The answer is True.")
                return True
            seen.add(number)
            say(f"{number} is new, so add it to the set.")
        say("We reached the end without a repeat. The answer is False.")
        return False
