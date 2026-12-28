LESSON = {
    "problem": "You get two words. Answer True if the second can be made by rearranging the letters of the first, using every letter exactly once.",
    "example": "s = \"listen\", t = \"silent\"\nAnswer: True\n\ns = \"rat\", t = \"car\"\nAnswer: False",
    "hints": [
        "Does the order of the letters matter?",
        "What must be true about how many times each letter appears?",
        "Count the letters of each word in a dictionary, then compare the two dictionaries.",
    ],
    "slow": "Sort the letters of both words and compare. It is short and correct, but sorting does more work than needed.",
    "insight": "Two words are anagrams exactly when each letter appears the same number of times in both. Counting takes one pass over each word.",
    "time": "O(n): each letter is looked at once.",
    "memory": "O(1) for lowercase English words: there are never more than 26 different letters to count.",
    "pattern": "Compare frequency counts.",
    "spot": "Order does not matter, but how many of each item does.",
    "related": ["anagram-groups", "permutation-string", "top-k-elements-in-list"],
}

ARGS = ["listen", "silent"]
EXPECT = True
VIEW = {"ptr": {"s": ["i"], "t": ["j"]}}


class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        say("Both words have the same length, so they might match. Now count the letters.")
        count_s, count_t = {}, {}
        for i, letter in enumerate(s):
            count_s[letter] = count_s.get(letter, 0) + 1
            say(f"First word: count one more \"{letter}\".")
        for j, letter in enumerate(t):
            count_t[letter] = count_t.get(letter, 0) + 1
            say(f"Second word: count one more \"{letter}\".")
        say("Compare the two counts. " + ("Every letter matches, so the answer is True." if count_s == count_t else "They differ, so the answer is False."))
        return count_s == count_t
