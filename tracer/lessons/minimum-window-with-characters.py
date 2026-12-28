LESSON = {
    "problem": 'Find the shortest stretch of s that contains every letter of t, including repeated letters.',
    "example": 's = "OUZODYXAZV", t = "XYZ"\nAnswer: "YXAZ"',
    "hints": ['First find any stretch that works.', 'Once it works, can you cut letters from the left?', 'Grow to the right until nothing is missing, then shrink from the left while it still works.'],
    "slow": 'Check every stretch against t: O(n²) or worse.',
    "insight": 'Expand until the window is good enough, then tighten it as far as possible, and repeat. A single number, how many letters are still missing, tells you when it is good.',
    "time": 'O(n + m).',
    "memory": 'O(k) for the letter counts.',
    "pattern": 'Grow, then shrink.',
    "spot": 'The shortest stretch that contains everything required.',
    "related": ['longest-substring-without-duplicates', 'permutation-string', 'sliding-window-maximum'],
}

ARGS = ["OUZODYXAZV", "XYZ"]
EXPECT = "YXAZ"
VIEW = {"ptr": {"s": ["left", "right"]}, "win": {"s": ["left", "right"]}}


class Solution:
    def minWindow(self, s, t):
        need = {}
        for letter in t:
            need[letter] = need.get(letter, 0) + 1
        missing = len(t)
        left, best = 0, ""
        say(f"We are missing {missing} letters of \"{t}\".")
        for right in range(len(s)):
            if s[right] in need:
                if need[s[right]] > 0:
                    missing -= 1
                need[s[right]] -= 1
                say(f"Found \"{s[right]}\". Still missing: {missing}.")
            while missing == 0:
                if not best or right - left + 1 < len(best):
                    best = s[left:right + 1]
                say(f"\"{s[left:right + 1]}\" has everything. Best: \"{best}\". Try cutting from the left.")
                if s[left] in need:
                    need[s[left]] += 1
                    if need[s[left]] > 0:
                        missing += 1
                left += 1
        say(f"The shortest window found is \"{best}\".")
        return best
