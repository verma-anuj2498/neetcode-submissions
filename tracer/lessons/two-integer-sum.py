LESSON = {
    "problem": "You get a list of numbers and a target. Find the two positions whose numbers add up to the target. Exactly one such pair exists, and you cannot use the same position twice.",
    "example": "numbers = [5, 11, 3, 8, 4], target = 7\nAnswer: [2, 4], because 3 + 4 = 7",
    "hints": [
        "If you pick one number, do you know exactly which other number you need?",
        "Checking every other number is slow. How could you remember the numbers you have already passed?",
        "Keep a dictionary of number → position. At each number, look up the one that is missing.",
    ],
    "slow": "Try every pair: take the first number and add it to each of the others, then do the same for the second, and so on. It works, but 10,000 numbers means about 50 million pairs.",
    "insight": "For each number there is only one partner that works: target minus that number. So the question is no longer \"which pair?\" but \"have I already seen the partner?\". A dictionary answers that instantly.",
    "time": "O(n): you walk the list once, and each lookup takes about the same time however big the dictionary gets.",
    "memory": "O(n): in the worst case you remember almost every number.",
    "pattern": "Trade memory for speed: store what you have seen in a hash map.",
    "spot": "You are looking for something that matches, pairs with or completes the current item.",
    "related": ["two-integer-sum-ii", "duplicate-integer", "three-integer-sum"],
}

ARGS = [[5, 11, 3, 8, 4], 7]
EXPECT = [2, 4]
VIEW = {"ptr": {"nums": ["i"]}}


class Solution:
    def twoSum(self, nums, target):
        seen = {}
        say(f"Start with an empty notebook called seen. We are looking for two numbers that make {target}.")
        for i, number in enumerate(nums):
            need = target - number
            say(f"Position {i} holds {number}. To reach {target} we need {need}.")
            if need in seen:
                say(f"{need} is in the notebook, at position {seen[need]}. Those two positions are the answer.")
                return [seen[need], i]
            seen[number] = i
            say(f"We have not seen {need} yet, so write down that {number} is at position {i}.")
