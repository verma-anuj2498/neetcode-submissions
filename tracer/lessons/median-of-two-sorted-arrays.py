LESSON = {
    "problem": 'Two lists are each sorted. Find the median of all their numbers together, faster than merging them.',
    "example": '[1, 3, 8] and [2, 4, 6, 9]\nTogether: 1 2 3 4 6 8 9\nAnswer: 4',
    "hints": ['The median splits all numbers into a left half and a right half.', "If you choose how many the first list gives to the left half, the second list's share is fixed.", 'Binary search that number until every left value is at most every right value.'],
    "slow": 'Merge both lists and take the middle: O(m + n).',
    "insight": 'You do not need the merged list, only the correct cut. Search for the cut in the shorter list; the cut in the other follows from the half size.',
    "time": 'O(log(min(m, n))).',
    "memory": 'O(1).',
    "pattern": 'Binary search for a partition.',
    "spot": 'A position in the combined order of sorted lists.',
    "related": ['binary-search', 'eating-bananas', 'find-minimum-in-rotated-sorted-array'],
}

ARGS = [[1, 3, 8], [2, 4, 6, 9]]
EXPECT = 4
VIEW = {"ptr": {"a": ["i"], "b": ["j"]}, "hide": ["nums1", "nums2"]}


class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        a, b = sorted([nums1, nums2], key=len)
        total = len(a) + len(b)
        half = total // 2
        low, high = 0, len(a)
        say(f"The left half needs {half} numbers. Search how many of them come from the shorter list.")
        while True:
            i = (low + high) // 2
            j = half - i
            a_left = a[i - 1] if i > 0 else float("-inf")
            a_right = a[i] if i < len(a) else float("inf")
            b_left = b[j - 1] if j > 0 else float("-inf")
            b_right = b[j] if j < len(b) else float("inf")
            say(f"Try {i} from the first and {j} from the second.")
            if a_left > b_right:
                high = i - 1
                say("The first list gives too many. Take fewer.")
            elif b_left > a_right:
                low = i + 1
                say("The first list gives too few. Take more.")
            else:
                say("Every number on the left is at most every number on the right. The cut is correct.")
                if total % 2:
                    return min(a_right, b_right)
                return (max(a_left, b_left) + min(a_right, b_right)) / 2
