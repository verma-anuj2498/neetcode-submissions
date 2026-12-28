LESSON = {
    "problem": 'You get a piece of text. Ignoring spaces, punctuation and capital letters, does it read the same forwards and backwards?',
    "example": '"Never odd or even"  →  True\n"Hello"              →  False',
    "hints": ['Which characters actually matter?', 'If it reads the same both ways, what is true about the first and last letters?', 'Put one finger at each end, compare, and move both inwards. Skip anything that is not a letter or digit.'],
    "slow": 'Make a cleaned copy of the text, reverse it and compare. It is short and correct, but builds two extra copies.',
    "insight": 'Compare from both ends at once. The first mismatch settles the answer, and no copy is needed.',
    "time": 'O(n): each character is visited once.',
    "memory": 'O(1): only two positions are stored.',
    "pattern": 'Two pointers moving inwards.',
    "spot": 'You compare the two ends of something, or anything symmetrical.',
    "related": ['two-integer-sum-ii', 'max-water-container', 'three-integer-sum'],
}

ARGS = ["Race, car!"]
EXPECT = True
VIEW = {"ptr": {"s": ["left", "right"]}, "win": {"s": ["left", "right"]}}


class Solution:
    def isPalindrome(self, s):
        left, right = 0, len(s) - 1
        say("Put one pointer on the first character and one on the last.")
        while left < right:
            if not s[left].isalnum():
                say(f"\"{s[left]}\" on the left is not a letter or digit, so skip it.")
                left += 1
            elif not s[right].isalnum():
                say(f"\"{s[right]}\" on the right is not a letter or digit, so skip it.")
                right -= 1
            elif s[left].lower() != s[right].lower():
                say(f"\"{s[left]}\" and \"{s[right]}\" differ, so this is not a palindrome.")
                return False
            else:
                say(f"\"{s[left]}\" matches \"{s[right]}\". Move both pointers inwards.")
                left += 1
                right -= 1
        say("The pointers met and everything matched. It is a palindrome.")
        return True
