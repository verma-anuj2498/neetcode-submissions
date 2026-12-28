LESSON = {
    "problem": "You get an unsorted list of numbers. Find the length of the longest run of consecutive numbers, such as 2, 3, 4, 5. Their order in the list does not matter.",
    "example": "numbers = [100, 4, 200, 1, 3, 2]\nAnswer: 4, because of the run 1, 2, 3, 4",
    "hints": [
        "If you could check instantly whether a number is present, how would you follow a run?",
        "Which numbers are worth starting a count from?",
        "Put everything in a set. Start counting only at numbers where number - 1 is missing.",
    ],
    "slow": "Sort the list and scan for runs. It is correct, but sorting costs O(n log n) and the problem can be done faster.",
    "insight": "A run has exactly one starting point: a number whose previous number is absent. Count upwards only from those, and no number is walked twice.",
    "time": "O(n): each number is checked as a start once and walked at most once.",
    "memory": "O(n) for the set.",
    "pattern": "Use a set, and only start work at the beginning of a chain.",
    "spot": "You need chains or runs, and the order of the input does not matter.",
    "related": ["duplicate-integer", "two-integer-sum", "top-k-elements-in-list"],
}

ARGS = [[100, 4, 200, 1, 3, 2]]
EXPECT = 4
VIEW = {"ptr": {"nums": []}}


class Solution:
    def longestConsecutive(self, nums):
        present = set(nums)
        best = 0
        say("Put all the numbers in a set, so we can check for any number instantly.")
        for number in present:
            if number - 1 in present:
                say(f"{number - 1} is present, so {number} is in the middle of a run. Skip it.")
                continue
            length = 1
            say(f"{number - 1} is missing, so a run starts at {number}.")
            while number + length in present:
                length += 1
                say(f"{number + length - 1} is present. The run is now {length} long.")
            best = max(best, length)
            say(f"The run ends here. The longest so far is {best}.")
        say(f"Every run has been measured. The answer is {best}.")
        return best
