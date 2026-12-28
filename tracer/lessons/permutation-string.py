LESSON = {
    "problem": 'Does the second text contain, as one unbroken stretch, the letters of the first text in any order?',
    "example": 's1 = "abc", s2 = "lecabee"\nAnswer: True, because "cab" is a rearrangement of "abc"',
    "hints": ['How long must the matching stretch be?', 'Order does not matter. What can you compare instead?', 'Slide a window the size of s1 and compare letter counts.'],
    "slow": 'Generate every rearrangement of s1 and search for each. The number of rearrangements explodes.',
    "insight": 'A rearrangement has exactly the same letter counts. Slide a window of fixed size, adding one letter and dropping one, and compare counts.',
    "time": 'O(n) for lowercase letters.',
    "memory": 'O(1): at most 26 counts.',
    "pattern": 'Fixed-size sliding window.',
    "spot": 'Looking for an anagram inside a longer text.',
    "related": ['is-anagram', 'longest-substring-without-duplicates', 'minimum-window-with-characters'],
}

ARGS = ["abc", "lecabee"]
EXPECT = True
VIEW = {"ptr": {"s2": ["left", "right"]}, "win": {"s2": ["left", "right"]}}


class Solution:
    def checkInclusion(self, s1, s2):
        need, window = {}, {}
        for letter in s1:
            need[letter] = need.get(letter, 0) + 1
        say(f"Count the letters of \"{s1}\". We need a window of {len(s1)} with the same counts.")
        left = 0
        for right in range(len(s2)):
            window[s2[right]] = window.get(s2[right], 0) + 1
            if right - left + 1 > len(s1):
                window[s2[left]] -= 1
                if window[s2[left]] == 0:
                    del window[s2[left]]
                left += 1
            say(f"The window is now \"{s2[left:right + 1]}\".")
            if window == need:
                say("The counts match, so the answer is True.")
                return True
        return False
