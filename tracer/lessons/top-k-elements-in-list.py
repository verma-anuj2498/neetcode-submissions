LESSON = {
    "problem": "You get a list of numbers and a number k. Return the k numbers that appear most often.",
    "example": "numbers = [1, 2, 2, 3, 3, 3], k = 2\nAnswer: [3, 2], because 3 appears three times and 2 appears twice",
    "hints": [
        "What do you need to know about each number before you can rank them?",
        "After counting, can you avoid sorting? How large can a count possibly be?",
        "Make one bucket for each possible count, drop each number into its bucket, then read the buckets from the highest down.",
    ],
    "slow": "Count every number, sort them by count and take the first k. It works well, but sorting costs O(n log n).",
    "insight": "A number cannot appear more times than the length of the list. So use the count itself as a position: bucket 3 holds the numbers seen three times. No sorting is needed.",
    "time": "O(n): counting, filling buckets and reading them are each one pass.",
    "memory": "O(n) for the counts and the buckets.",
    "pattern": "Bucket sort: use a small whole number, such as a count, as a list index.",
    "spot": "You are asked for the most or least frequent items.",
    "related": ["anagram-groups", "is-anagram", "longest-consecutive-sequence"],
}

ARGS = [[1, 2, 2, 3, 3, 3], 2]
EXPECT = [3, 2]
VIEW = {"ptr": {"nums": [], "buckets": ["times"]}}


class Solution:
    def topKFrequent(self, nums, k):
        count = {}
        for number in nums:
            count[number] = count.get(number, 0) + 1
            say(f"Count one more {number}.")
        buckets = [[] for _ in range(len(nums) + 1)]
        say("Make one empty bucket for each possible count, from 0 up to the length of the list.")
        for number, times in count.items():
            buckets[times].append(number)
            say(f"{number} has a count of {times}, so it goes into bucket {times}.")
        result = []
        for times in range(len(buckets) - 1, 0, -1):
            for number in buckets[times]:
                result.append(number)
                say(f"Reading from the fullest end, take {number} from bucket {times}.")
                if len(result) == k:
                    say(f"We have {k} numbers, so we are done.")
                    return result
