LESSON = {
    "problem": 'Find the length of the longest stretch of neighbouring characters in which no character repeats.',
    "example": '"zxyzxyz"  →  3  ("xyz")\n"bbbb"     →  1',
    "hints": ['Think of a window that slides along the text.', 'When the new character is already inside the window, what has to go?', 'Remove characters from the left until the new one is no longer a repeat.'],
    "slow": 'Check every possible stretch for repeats: O(n²) or worse.',
    "insight": 'Grow a window to the right. When it would contain a repeat, shrink it from the left. Neither edge ever moves backwards.',
    "time": 'O(n).',
    "memory": 'O(k), where k is the number of different characters.',
    "pattern": 'Sliding window with a set.',
    "spot": 'The longest or shortest stretch that satisfies a rule.',
    "related": ['longest-repeating-substring-with-replacement', 'permutation-string', 'minimum-window-with-characters'],
}

ARGS = ["zxyzxyz"]
EXPECT = 3
VIEW = {"ptr": {"s": ["left", "right"]}, "win": {"s": ["left", "right"]}}


class Solution:
    def lengthOfLongestSubstring(self, s):
        window = set()
        left, best = 0, 0
        say("The window starts empty.")
        for right in range(len(s)):
            while s[right] in window:
                say(f"\"{s[right]}\" is already in the window. Remove \"{s[left]}\" from the left.")
                window.remove(s[left])
                left += 1
            window.add(s[right])
            best = max(best, right - left + 1)
            say(f"Add \"{s[right]}\". The window is {right - left + 1} long. Best: {best}.")
        return best
