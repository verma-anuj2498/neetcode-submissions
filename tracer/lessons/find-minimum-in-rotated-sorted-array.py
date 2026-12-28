LESSON = {
    "problem": 'A sorted list was rotated: some numbers moved from the front to the back. Find the smallest number quickly.',
    "example": '[1, 2, 3, 4, 5, 6] rotated → [3, 4, 5, 6, 1, 2]\nAnswer: 1',
    "hints": ['The list is two sorted pieces. Where is the smallest value?', 'Compare the middle with the right end.', 'If middle > right, the minimum is to the right; otherwise it is at middle or to the left.'],
    "slow": 'Look at every number: O(n).',
    "insight": 'Comparing the middle with the right end tells you which half contains the drop, so half of the list can be discarded each time.',
    "time": 'O(log n).',
    "memory": 'O(1).',
    "pattern": 'Binary search on a rotated list.',
    "spot": 'Sorted data with one break in it.',
    "related": ['find-target-in-rotated-sorted-array', 'binary-search', 'search-2d-matrix'],
}

ARGS = [[3, 4, 5, 6, 1, 2]]
EXPECT = 1
VIEW = {"ptr": {"nums": ["left", "mid", "right"]}, "win": {"nums": ["left", "right"]}}


class Solution:
    def findMin(self, nums):
        left, right = 0, len(nums) - 1
        say("The minimum is somewhere in the whole list.")
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                say(f"Middle {nums[mid]} is above the right end {nums[right]}, so the drop is to the right.")
                left = mid + 1
            else:
                say(f"Middle {nums[mid]} is not above {nums[right]}, so the minimum is here or to the left.")
                right = mid
        say(f"One number is left: {nums[left]}.")
        return nums[left]
