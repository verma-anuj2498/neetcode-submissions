LESSON = {
    "problem": 'You may change at most k letters in the text. What is the longest stretch you can then make out of one single letter?',
    "example": 's = "AAABABB", k = 1\nAnswer: 5 (change one B to get "AAAAA")',
    "hints": ['Inside a stretch, which letter should you keep?', 'How many changes does a stretch need?', 'Changes needed = window length - count of its most common letter. Shrink when that exceeds k.'],
    "slow": 'Try every stretch and count its letters: O(n²) or worse.',
    "insight": 'A window is valid when everything except its most common letter fits within k changes. Grow it, and shrink only when it breaks that rule.',
    "time": 'O(26 × n), which is O(n) for capital letters.',
    "memory": 'O(1): at most 26 counts.',
    "pattern": 'Sliding window with letter counts.',
    "spot": 'The longest stretch allowing a limited number of exceptions.',
    "related": ['longest-substring-without-duplicates', 'permutation-string', 'minimum-window-with-characters'],
}

ARGS = ["AAABABB", 1]
EXPECT = 5
VIEW = {"ptr": {"s": ["left", "right"]}, "win": {"s": ["left", "right"]}}


class Solution:
    def characterReplacement(self, s, k):
        count = {}
        left, best = 0, 0
        say(f"We may change at most {k} letter(s).")
        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            say(f"Take in \"{s[right]}\". The window needs {right - left + 1 - max(count.values())} change(s).")
            while right - left + 1 - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
                say("That is too many changes. Shrink the window from the left.")
            best = max(best, right - left + 1)
            say(f"This window works. Best length so far: {best}.")
        return best
